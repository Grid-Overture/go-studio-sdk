# SPDX-License-Identifier: AGPL-3.0-or-later
"""
Every request that makes something (a job, an upload, a project) carries an Idempotency-Key
(API contract 1.1.0): a fresh one each call unless the caller gives its own, and the same one
on its single retry after a transport error or a 502, 503 or 504, so that a lost answer never
makes a second job. A key the API saw with another request raises IdempotencyKeyReusedError.
"""

import json
import re
import uuid

import httpx2
import pytest
from sdk_fakes import STORAGE, job_body, ok, problem, project_body, version_body
from test_sdk_client import queue_import

import gridoverture as go

HEX_KEY = re.compile(r"[0-9a-f]{32}")


@pytest.fixture(autouse=True)
def no_pause(monkeypatch):
    """Retries without waiting; the pauses asked for."""
    paused = []
    monkeypatch.setattr("gridoverture._api.time.sleep", paused.append)
    return paused


@pytest.fixture
def version(client, api):
    body = version_body(project_body()["id"])
    api.on("GET", f"/versions/{body['id']}", ok(body))
    return client.get_version(body["id"])


def lost(request):
    raise httpx2.ConnectError("the connection dropped", request=request)


def keys(api, path):
    return [request.headers.get("idempotency-key") for request in api.sent("POST", path)]


def test_a_transport_error_is_retried_once_with_the_same_key(version, api, no_pause):
    job_id = uuid.uuid4()
    api.on("POST", "/power-flows", lost, ok(job_body("power_flow", job_id=job_id), status=202))

    job = version.power_flow()

    assert job.id == job_id
    sent = keys(api, "/power-flows")
    assert len(sent) == 2 and sent[0] == sent[1] and HEX_KEY.fullmatch(sent[0])
    assert no_pause == [0.5]


@pytest.mark.parametrize("status", [502, 503, 504])
def test_a_gateway_failure_is_retried_once_and_then_surfaces(version, api, status):
    api.on("POST", "/validations", problem(status, "upstream failed"))
    with pytest.raises(go.ServerError):
        version.validate()
    sent = keys(api, "/validations")
    assert len(sent) == 2 and sent[0] == sent[1]


def test_a_second_transport_error_surfaces(version, api):
    api.on("POST", "/exports", lost)
    with pytest.raises(httpx2.TransportError):
        version.export("raw")
    assert len(api.sent("POST", "/exports")) == 2


@pytest.mark.parametrize("status", [400, 409, 422, 429, 500])
def test_an_answer_of_the_api_itself_is_never_retried(version, api, status):
    api.on("POST", "/power-flows", problem(status, "refused"))
    with pytest.raises(go.ApiError):
        version.power_flow()
    assert len(api.sent("POST", "/power-flows")) == 1


def test_each_call_has_a_key_of_its_own_and_a_callers_key_is_sent_as_given(version, api):
    api.on("POST", "/power-flows", ok(job_body("power_flow"), status=202))
    version.power_flow()
    version.power_flow()
    version.power_flow(idempotency_key="nightly-run_7.flow")
    first, second, given = keys(api, "/power-flows")
    assert first != second and given == "nightly-run_7.flow"


@pytest.mark.parametrize("key", ["", "has space", "x" * 101, "ñ"])
def test_a_key_the_api_would_refuse_is_refused_before_any_request(version, api, key):
    with pytest.raises(ValueError):
        version.power_flow(idempotency_key=key)
    assert api.sent("POST", "/power-flows") == []


def test_a_key_reused_with_another_request_raises_its_own_error(version, api):
    body = json.loads(problem(422, "this Idempotency-Key came with another request").content)
    refusal = {**body, "code": "idempotency_key_reused"}
    api.on("POST", "/exports", httpx2.Response(422, json=refusal))

    with pytest.raises(go.IdempotencyKeyReusedError) as raised:
        version.export("cgmes", idempotency_key="export-1")

    assert isinstance(raised.value, go.InvalidRequestError)
    assert (raised.value.key, raised.value.code) == ("export-1", "idempotency_key_reused")
    assert len(api.sent("POST", "/exports")) == 1


def test_every_call_that_makes_something_sends_a_key(client, version, api):
    for path, kind in [("/validations", "validation"), ("/exports", "export")]:
        api.on("POST", path, ok(job_body(kind), status=202))
    api.on("POST", f"/projects/{version.project_id}/versions", ok(job_body("edit"), status=202))
    api.on("POST", "/projects", ok(project_body("New"), status=201))
    version.validate()
    version.export("raw")
    version.edit([go.SetAttribute("line-1", "IdentifiedObject.name", "L1")])
    client.projects.create("New", idempotency_key="project-new")
    for path in ("/validations", "/exports", f"/projects/{version.project_id}/versions"):
        assert HEX_KEY.fullmatch(keys(api, path)[0]), path
    assert keys(api, "/projects") == ["project-new"]


def test_an_import_keys_its_upload_and_its_version_apart_and_retries_its_bytes(
    client, api, tmp_path, monkeypatch
):
    monkeypatch.setattr("gridoverture.jobs.time.sleep", lambda seconds: None)
    project = project_body()
    api.on("GET", "/projects", ok([project]))
    data = b"function mpc = case14\n"
    upload_id, _, _ = queue_import(api, project, data)
    api.on("PUT", f"/bucket/upload/{upload_id}", lost, httpx2.Response(200))
    path = tmp_path / "case14.m"
    path.write_bytes(data)

    client.projects.get("IEEE 14").versions.import_file(path, idempotency_key="case14-import")

    assert keys(api, "/uploads") == ["case14-import.upload"]
    assert keys(api, f"/projects/{project['id']}/versions") == ["case14-import.version"]
    assert len(api.sent("PUT", f"/bucket/upload/{upload_id}")) == 2
    assert STORAGE in str(api.sent("PUT", f"/bucket/upload/{upload_id}")[0].url)
    with pytest.raises(ValueError):  # its key and ".version" must fit the API's 100
        client.projects.get("IEEE 14").versions.import_file(path, idempotency_key="k" * 93)

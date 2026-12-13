# SPDX-License-Identifier: AGPL-3.0-or-later
"""
The lists come a page at a time (API contract 1.1.0): the SDK follows `Link rel="next"` by its
cursor until a page comes without one, sends the `limit` asked for, reads each page only when the
iteration needs it, and refuses a Link it cannot follow. `list_all` collects them under a cap it
is given and never drops one silently.
"""

import httpx2
import pytest
from sdk_fakes import job_body, ok, problem, project_body, version_body

import gridoverture as go


def page(rows, cursor=None, limit=100, link=None):
    """An answer of one page; with a cursor, the Link to the next one, as the API writes it."""
    if link is None and cursor is not None:
        link = f'<?limit={limit}&before={cursor}>; rel="next"'
    return httpx2.Response(200, json=rows, headers={} if link is None else {"Link": link})


def by_cursor(pages):
    """An answer that picks the page by the request's `before`, as the API does."""
    return lambda request: pages[request.url.params.get("before")]


def test_two_pages_are_followed_and_the_last_one_stops(client, api):
    first, second, third = (project_body(f"P{n}") for n in range(3))
    api.on(
        "GET", "/projects", by_cursor({None: page([first, second], "c1", 2), "c1": page([third])})
    )

    names = [project.name for project in client.projects.list(limit=2)]

    assert names == ["P0", "P1", "P2"]
    sent = api.sent("GET", "/projects")
    assert [dict(request.url.params) for request in sent] == [
        {"limit": "2"},
        {"limit": "2", "before": "c1"},
    ]


def test_a_page_is_read_only_when_the_iteration_reaches_it(client, api):
    pages = {None: page([project_body("IEEE 14")], "c1"), "c1": page([project_body("Other")])}
    api.on("GET", "/projects", by_cursor(pages))

    found = client.projects.get("IEEE 14")

    assert found.name == "IEEE 14"
    assert len(api.sent("GET", "/projects")) == 1


def test_a_refusal_raises_at_the_call_and_an_error_midway_after_the_rows_before_it(client, api):
    api.on("GET", "/projects", problem(401, "sign in"))
    with pytest.raises(go.AuthenticationError):
        client.projects.list()  # the first page is read at once

    pages = {None: page([project_body("P0")], "c1"), "c1": problem(503, "unavailable")}
    api.on("GET", "/projects", by_cursor(pages))
    rows = client.projects.list()
    assert next(rows).name == "P0"
    with pytest.raises(go.ServerError):
        next(rows)


@pytest.mark.parametrize(
    "link",
    [
        "?limit=2&before=c1; rel=next",  # no <target>
        '<?limit=2>; rel="next"',  # no cursor
        '<?limit=2&before=a&before=b>; rel="next"',  # two cursors
        '<https://elsewhere.test/v1/projects?before=c1>; rel="next"',  # another host
        '<http://api.test/v1/jobs?before=c1>; rel="next"',  # another path
    ],
)
def test_a_link_the_sdk_cannot_follow_raises(client, api, link):
    api.on("GET", "/projects", page([project_body("P0")], link=link))
    rows = client.projects.list()
    assert next(rows).name == "P0"
    with pytest.raises(go.UnexpectedAnswerError):
        next(rows)
    assert len(api.sent("GET", "/projects")) == 1  # nothing was sent anywhere else


def test_a_link_on_the_same_path_or_with_another_rel_is_taken_as_the_api_means_it(client, api):
    same = '<http://api.test/v1/projects?limit=1&before=c1>; rel="next"'
    previous = '<?before=c0>; rel="prev"'
    api.on(
        "GET",
        "/projects",
        by_cursor(
            {
                None: page([project_body("P0")], link=same),
                "c1": page([project_body("P1")], link=previous),
            }
        ),
    )
    assert [project.name for project in client.projects.list()] == ["P0", "P1"]


def test_a_cursor_handed_again_raises_rather_than_loop(client, api):
    api.on("GET", "/projects", page([project_body("P0")], "c1"))
    with pytest.raises(go.UnexpectedAnswerError):
        list(client.projects.list())
    assert len(api.sent("GET", "/projects")) == 2


@pytest.mark.parametrize("limit", [0, 201, -1, True])
def test_a_limit_out_of_the_apis_range_is_refused_before_any_request(client, api, limit):
    with pytest.raises(ValueError):
        client.projects.list(limit=limit)
    assert api.requests == []


def test_list_all_returns_every_row_under_its_cap_and_raises_past_it(client, api):
    pages = {
        None: page([project_body("P0"), project_body("P1")], "c1"),
        "c1": page([project_body("P2")]),
    }
    api.on("GET", "/projects", by_cursor(pages))

    assert [p.name for p in client.projects.list_all(max_items=3)] == ["P0", "P1", "P2"]
    with pytest.raises(go.TooManyResultsError) as raised:
        client.projects.list_all(max_items=2)
    assert raised.value.max_items == 2
    with pytest.raises(ValueError):
        client.projects.list_all(max_items=0)


def test_versions_and_jobs_follow_their_pages_and_latest_reads_one(client, api):
    project = project_body()
    newest, oldest = version_body(project["id"]), version_body(project["id"])
    path = f"/projects/{project['id']}/versions"
    api.on("GET", f"/projects/{project['id']}", ok(project))
    api.on("GET", path, by_cursor({None: page([newest], "v1", 1), "v1": page([oldest])}))
    found = client.projects.get_by_id(project["id"])

    assert [str(v.id) for v in found.versions.list_all(max_items=10)] == [
        newest["id"],
        oldest["id"],
    ]
    assert str(found.versions.latest().id) == newest["id"]
    assert dict(api.sent("GET", path)[-1].url.params) == {"limit": "1"}

    first, second = job_body("export"), job_body("validation")
    api.on("GET", "/jobs", by_cursor({None: page([first], "j1", 50), "j1": page([second])}))
    assert [job.kind for job in client.jobs.list()] == ["export", "validation"]
    assert dict(api.sent("GET", "/jobs")[0].url.params) == {"limit": "50"}

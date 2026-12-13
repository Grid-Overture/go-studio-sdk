from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.artifact import Artifact
from ...models.problem import Problem
from ...models.upload_done import UploadDone
from typing import cast
from uuid import UUID



def _get_kwargs(
    upload_id: UUID,
    *,
    body: UploadDone,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/uploads/{upload_id}/complete".format(upload_id=quote(str(upload_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Artifact | Problem | None:
    if response.status_code == 200:
        response_200 = Artifact.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = Artifact.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())



        return response_404

    if response.status_code == 408:
        response_408 = Problem.from_dict(response.json())



        return response_408

    if response.status_code == 413:
        response_413 = Problem.from_dict(response.json())



        return response_413

    if response.status_code == 422:
        response_422 = Problem.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Problem.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Problem.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Problem.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())



        return response_503

    if response.status_code == 504:
        response_504 = Problem.from_dict(response.json())



        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Artifact | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UploadDone,

) -> Response[Artifact | Problem]:
    """ Complete an upload

     Turn the bytes sent to an upload's URL into an artifact, once they hash to the `sha256`
    given. 422 with the code `upload_purpose` for an upload not asked for through `POST /uploads`,
    such as a report's attachment, or one expired over an hour ago. 422 when nothing was sent,
    when more was sent than the upload declared, or when what arrived has another hash: ask for a
    new upload and send the file again, as that upload is refused for good, every later complete
    of it answering 422 with the code `upload_refused`. 429 with the code `storage_quota` when the
    file no longer fits in your organization's or personal space's storage: the upload stays yours
    until its URL expires, and completes once space is freed.

    Safe to retry: for 90 minutes, a complete of an upload the same user completed already answers
    200 with its artifact, while they may still read or import it. 404 when another user asked for
    it or completed it.

    The artifact is yours to read and use for a day after you complete it, and a complete of the
    same bytes again starts that day over. Past it, an artifact you have not made a draft, a
    version or a job's source is deleted; one that is stays readable through what it became.

    Args:
        upload_id (UUID): The `upload_id` the upload was given.
        body (UploadDone): What was uploaded: the hash that proves it arrived whole, and what kind
            of file it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Artifact | Problem]
     """


    kwargs = _get_kwargs(
        upload_id=upload_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UploadDone,

) -> Artifact | Problem | None:
    """ Complete an upload

     Turn the bytes sent to an upload's URL into an artifact, once they hash to the `sha256`
    given. 422 with the code `upload_purpose` for an upload not asked for through `POST /uploads`,
    such as a report's attachment, or one expired over an hour ago. 422 when nothing was sent,
    when more was sent than the upload declared, or when what arrived has another hash: ask for a
    new upload and send the file again, as that upload is refused for good, every later complete
    of it answering 422 with the code `upload_refused`. 429 with the code `storage_quota` when the
    file no longer fits in your organization's or personal space's storage: the upload stays yours
    until its URL expires, and completes once space is freed.

    Safe to retry: for 90 minutes, a complete of an upload the same user completed already answers
    200 with its artifact, while they may still read or import it. 404 when another user asked for
    it or completed it.

    The artifact is yours to read and use for a day after you complete it, and a complete of the
    same bytes again starts that day over. Past it, an artifact you have not made a draft, a
    version or a job's source is deleted; one that is stays readable through what it became.

    Args:
        upload_id (UUID): The `upload_id` the upload was given.
        body (UploadDone): What was uploaded: the hash that proves it arrived whole, and what kind
            of file it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Artifact | Problem
     """


    return sync_detailed(
        upload_id=upload_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UploadDone,

) -> Response[Artifact | Problem]:
    """ Complete an upload

     Turn the bytes sent to an upload's URL into an artifact, once they hash to the `sha256`
    given. 422 with the code `upload_purpose` for an upload not asked for through `POST /uploads`,
    such as a report's attachment, or one expired over an hour ago. 422 when nothing was sent,
    when more was sent than the upload declared, or when what arrived has another hash: ask for a
    new upload and send the file again, as that upload is refused for good, every later complete
    of it answering 422 with the code `upload_refused`. 429 with the code `storage_quota` when the
    file no longer fits in your organization's or personal space's storage: the upload stays yours
    until its URL expires, and completes once space is freed.

    Safe to retry: for 90 minutes, a complete of an upload the same user completed already answers
    200 with its artifact, while they may still read or import it. 404 when another user asked for
    it or completed it.

    The artifact is yours to read and use for a day after you complete it, and a complete of the
    same bytes again starts that day over. Past it, an artifact you have not made a draft, a
    version or a job's source is deleted; one that is stays readable through what it became.

    Args:
        upload_id (UUID): The `upload_id` the upload was given.
        body (UploadDone): What was uploaded: the hash that proves it arrived whole, and what kind
            of file it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Artifact | Problem]
     """


    kwargs = _get_kwargs(
        upload_id=upload_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UploadDone,

) -> Artifact | Problem | None:
    """ Complete an upload

     Turn the bytes sent to an upload's URL into an artifact, once they hash to the `sha256`
    given. 422 with the code `upload_purpose` for an upload not asked for through `POST /uploads`,
    such as a report's attachment, or one expired over an hour ago. 422 when nothing was sent,
    when more was sent than the upload declared, or when what arrived has another hash: ask for a
    new upload and send the file again, as that upload is refused for good, every later complete
    of it answering 422 with the code `upload_refused`. 429 with the code `storage_quota` when the
    file no longer fits in your organization's or personal space's storage: the upload stays yours
    until its URL expires, and completes once space is freed.

    Safe to retry: for 90 minutes, a complete of an upload the same user completed already answers
    200 with its artifact, while they may still read or import it. 404 when another user asked for
    it or completed it.

    The artifact is yours to read and use for a day after you complete it, and a complete of the
    same bytes again starts that day over. Past it, an artifact you have not made a draft, a
    version or a job's source is deleted; one that is stays readable through what it became.

    Args:
        upload_id (UUID): The `upload_id` the upload was given.
        body (UploadDone): What was uploaded: the hash that proves it arrived whole, and what kind
            of file it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Artifact | Problem
     """


    return (await asyncio_detailed(
        upload_id=upload_id,
client=client,
body=body,

    )).parsed

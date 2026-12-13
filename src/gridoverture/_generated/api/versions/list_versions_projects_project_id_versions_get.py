from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem import Problem
from ...models.version import Version
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    project_id: UUID,
    *,
    limit: int | Unset = 100,
    before: None | str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_before: None | str | Unset
    if isinstance(before, Unset):
        json_before = UNSET
    else:
        json_before = before
    params["before"] = json_before


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/projects/{project_id}/versions".format(project_id=quote(str(project_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Problem | list[Version] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = Version.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())



        return response_404

    if response.status_code == 408:
        response_408 = Problem.from_dict(response.json())



        return response_408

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Problem | list[Version]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    before: None | str | Unset = UNSET,

) -> Response[Problem | list[Version]]:
    """ List a project's versions

     A project's versions, the newest first, a page at a time. A version's `summary` is empty here
    when it is long: read the version for the whole one.

    Args:
        project_id (UUID): The project's id.
        limit (int | Unset): How many at most, up to 200. The `Link` header of the answer, with
            `rel="next"`, gives the next page when there is one. Default: 100.
        before (None | str | Unset): The cursor of the next page, as the previous page's `Link`
            `rel="next"` gave it. Absent for the first page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | list[Version]]
     """


    kwargs = _get_kwargs(
        project_id=project_id,
limit=limit,
before=before,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    before: None | str | Unset = UNSET,

) -> Problem | list[Version] | None:
    """ List a project's versions

     A project's versions, the newest first, a page at a time. A version's `summary` is empty here
    when it is long: read the version for the whole one.

    Args:
        project_id (UUID): The project's id.
        limit (int | Unset): How many at most, up to 200. The `Link` header of the answer, with
            `rel="next"`, gives the next page when there is one. Default: 100.
        before (None | str | Unset): The cursor of the next page, as the previous page's `Link`
            `rel="next"` gave it. Absent for the first page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | list[Version]
     """


    return sync_detailed(
        project_id=project_id,
client=client,
limit=limit,
before=before,

    ).parsed

async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    before: None | str | Unset = UNSET,

) -> Response[Problem | list[Version]]:
    """ List a project's versions

     A project's versions, the newest first, a page at a time. A version's `summary` is empty here
    when it is long: read the version for the whole one.

    Args:
        project_id (UUID): The project's id.
        limit (int | Unset): How many at most, up to 200. The `Link` header of the answer, with
            `rel="next"`, gives the next page when there is one. Default: 100.
        before (None | str | Unset): The cursor of the next page, as the previous page's `Link`
            `rel="next"` gave it. Absent for the first page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | list[Version]]
     """


    kwargs = _get_kwargs(
        project_id=project_id,
limit=limit,
before=before,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    before: None | str | Unset = UNSET,

) -> Problem | list[Version] | None:
    """ List a project's versions

     A project's versions, the newest first, a page at a time. A version's `summary` is empty here
    when it is long: read the version for the whole one.

    Args:
        project_id (UUID): The project's id.
        limit (int | Unset): How many at most, up to 200. The `Link` header of the answer, with
            `rel="next"`, gives the next page when there is one. Default: 100.
        before (None | str | Unset): The cursor of the next page, as the previous page's `Link`
            `rel="next"` gave it. Absent for the first page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | list[Version]
     """


    return (await asyncio_detailed(
        project_id=project_id,
client=client,
limit=limit,
before=before,

    )).parsed

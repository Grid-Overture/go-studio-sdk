from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.artifact import Artifact
from ...models.problem import Problem
from typing import cast
from uuid import UUID



def _get_kwargs(
    artifact_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/artifacts/{artifact_id}".format(artifact_id=quote(str(artifact_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Artifact | Problem | None:
    if response.status_code == 200:
        response_200 = Artifact.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Artifact | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    artifact_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Artifact | Problem]:
    """ Read an artifact

     A stored file and a `download_url` for it, valid for 30 minutes: `GET` it with no
    `Authorization` header. It is how a version's model, and the result and the report of a job,
    are fetched.

    Args:
        artifact_id (UUID): The artifact's id.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Artifact | Problem]
     """


    kwargs = _get_kwargs(
        artifact_id=artifact_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    artifact_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Artifact | Problem | None:
    """ Read an artifact

     A stored file and a `download_url` for it, valid for 30 minutes: `GET` it with no
    `Authorization` header. It is how a version's model, and the result and the report of a job,
    are fetched.

    Args:
        artifact_id (UUID): The artifact's id.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Artifact | Problem
     """


    return sync_detailed(
        artifact_id=artifact_id,
client=client,

    ).parsed

async def asyncio_detailed(
    artifact_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Artifact | Problem]:
    """ Read an artifact

     A stored file and a `download_url` for it, valid for 30 minutes: `GET` it with no
    `Authorization` header. It is how a version's model, and the result and the report of a job,
    are fetched.

    Args:
        artifact_id (UUID): The artifact's id.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Artifact | Problem]
     """


    kwargs = _get_kwargs(
        artifact_id=artifact_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    artifact_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Artifact | Problem | None:
    """ Read an artifact

     A stored file and a `download_url` for it, valid for 30 minutes: `GET` it with no
    `Authorization` header. It is how a version's model, and the result and the report of a job,
    are fetched.

    Args:
        artifact_id (UUID): The artifact's id.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Artifact | Problem
     """


    return (await asyncio_detailed(
        artifact_id=artifact_id,
client=client,

    )).parsed

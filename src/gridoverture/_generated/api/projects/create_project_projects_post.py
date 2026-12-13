from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem import Problem
from ...models.project import Project
from ...models.project_in import ProjectIn
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: ProjectIn,
    idempotency_key: None | str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Problem | Project | None:
    if response.status_code == 201:
        response_201 = Project.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Problem | Project]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ProjectIn,
    idempotency_key: None | str | Unset = UNSET,

) -> Response[Problem | Project]:
    """ Create a project

     Create an empty project of the user's, which only they see until they share it. Its model
    comes with its first version: upload a file and import it. Past the projects one user may
    have, `429` with the code `project_quota`: delete the ones no longer needed.

    Safe to retry with an `Idempotency-Key`: the same request with the key answers the project the
    first one created, as it is now, and creates no other. The same key with another request
    answers `422` with the code `idempotency_key_reused`. Should that project be deleted while the
    retry reads it, the answer is `404`: sent again, the request creates a new one.

    Args:
        idempotency_key (None | str | Unset): A key of your own for this request, 1 to 100 of `A-Z
            a-z 0-9 . _ -`, new for each thing you mean to make: sent again with the same request
            within 24 hours, it answers what the first one made, the job it queued or the project it
            created, and makes no other. Sent with another request, 422 with the code
            `idempotency_key_reused`. Another user's key is theirs.
        body (ProjectIn): A new project.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Project]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: ProjectIn,
    idempotency_key: None | str | Unset = UNSET,

) -> Problem | Project | None:
    """ Create a project

     Create an empty project of the user's, which only they see until they share it. Its model
    comes with its first version: upload a file and import it. Past the projects one user may
    have, `429` with the code `project_quota`: delete the ones no longer needed.

    Safe to retry with an `Idempotency-Key`: the same request with the key answers the project the
    first one created, as it is now, and creates no other. The same key with another request
    answers `422` with the code `idempotency_key_reused`. Should that project be deleted while the
    retry reads it, the answer is `404`: sent again, the request creates a new one.

    Args:
        idempotency_key (None | str | Unset): A key of your own for this request, 1 to 100 of `A-Z
            a-z 0-9 . _ -`, new for each thing you mean to make: sent again with the same request
            within 24 hours, it answers what the first one made, the job it queued or the project it
            created, and makes no other. Sent with another request, 422 with the code
            `idempotency_key_reused`. Another user's key is theirs.
        body (ProjectIn): A new project.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Project
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ProjectIn,
    idempotency_key: None | str | Unset = UNSET,

) -> Response[Problem | Project]:
    """ Create a project

     Create an empty project of the user's, which only they see until they share it. Its model
    comes with its first version: upload a file and import it. Past the projects one user may
    have, `429` with the code `project_quota`: delete the ones no longer needed.

    Safe to retry with an `Idempotency-Key`: the same request with the key answers the project the
    first one created, as it is now, and creates no other. The same key with another request
    answers `422` with the code `idempotency_key_reused`. Should that project be deleted while the
    retry reads it, the answer is `404`: sent again, the request creates a new one.

    Args:
        idempotency_key (None | str | Unset): A key of your own for this request, 1 to 100 of `A-Z
            a-z 0-9 . _ -`, new for each thing you mean to make: sent again with the same request
            within 24 hours, it answers what the first one made, the job it queued or the project it
            created, and makes no other. Sent with another request, 422 with the code
            `idempotency_key_reused`. Another user's key is theirs.
        body (ProjectIn): A new project.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Project]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ProjectIn,
    idempotency_key: None | str | Unset = UNSET,

) -> Problem | Project | None:
    """ Create a project

     Create an empty project of the user's, which only they see until they share it. Its model
    comes with its first version: upload a file and import it. Past the projects one user may
    have, `429` with the code `project_quota`: delete the ones no longer needed.

    Safe to retry with an `Idempotency-Key`: the same request with the key answers the project the
    first one created, as it is now, and creates no other. The same key with another request
    answers `422` with the code `idempotency_key_reused`. Should that project be deleted while the
    retry reads it, the answer is `404`: sent again, the request creates a new one.

    Args:
        idempotency_key (None | str | Unset): A key of your own for this request, 1 to 100 of `A-Z
            a-z 0-9 . _ -`, new for each thing you mean to make: sent again with the same request
            within 24 hours, it answers what the first one made, the job it queued or the project it
            created, and makes no other. Sent with another request, 422 with the code
            `idempotency_key_reused`. Another user's key is theirs.
        body (ProjectIn): A new project.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Project
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed

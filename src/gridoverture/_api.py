# SPDX-License-Identifier: AGPL-3.0-or-later
"""
How the hand-written layer speaks HTTP: to the API through the generated client, turning every
error answer into an ApiError, and to storage through the signed URLs the API hands out, with a
client of its own that never carries the token.
"""

from __future__ import annotations

import hashlib
import re
import time
import uuid
from typing import Any

import httpx2

from ._generated.api.artifacts import get_artifact_artifacts_artifact_id_get
from ._generated.api.uploads import (
    complete_upload_uploads_upload_id_complete_post,
    request_upload_uploads_post,
)
from ._generated.client import Client as GeneratedClient
from ._generated.models import Artifact, UploadDone, UploadRequest
from .errors import IdempotencyKeyReusedError, error_from

# What the API takes as an Idempotency-Key: 1 to 100 of these characters.
KEY = re.compile(r"[A-Za-z0-9._-]{1,100}")
# A lost answer, or one from a proxy that never reached the API, is retried once, with the same key.
RETRIED_STATUSES = frozenset({502, 503, 504})
RETRY_PAUSE_SECONDS = 0.5


def new_key() -> str:
    """A fresh Idempotency-Key, for a request that makes one thing."""
    return uuid.uuid4().hex


def checked_key(key: str | None, longest: int = 100) -> str:
    """The caller's key, or a fresh one; ValueError for one the API would refuse."""
    if key is None:
        return new_key()
    if not isinstance(key, str) or not KEY.fullmatch(key) or len(key) > longest:
        raise ValueError(f"an idempotency key is 1 to {longest} of A-Z a-z 0-9 . _ -, not {key!r}")
    return key


class Api:
    def __init__(self, http_client: httpx2.Client, files_client: httpx2.Client):
        self.generated = GeneratedClient(base_url=str(http_client.base_url))
        self.generated.set_httpx_client(http_client)
        self.http = http_client
        self.files = files_client

    def send(self, endpoint: Any, **arguments: Any) -> httpx2.Response:
        """
        Send a generated endpoint's request and return the answer; an ApiError for an error one.
        The request is built by the generated module and sent here, so that an error answer is
        never parsed as a success (a proxy's 502 is no JSON) and its headers stay readable.
        """
        response = self.http.request(**endpoint._get_kwargs(**arguments))
        if response.status_code >= 400:
            raise error_from(response.status_code, response.content, response.headers)
        return response

    def parsed(self, endpoint: Any, response: httpx2.Response) -> Any:
        """What a generated endpoint makes of a successful answer."""
        return endpoint._parse_response(client=self.generated, response=response)

    def call(self, endpoint: Any, **arguments: Any) -> Any:
        """Call a generated endpoint and return what it parsed; an ApiError for an error answer."""
        return self.parsed(endpoint, self.send(endpoint, **arguments))

    def make(self, endpoint: Any, key: str, **arguments: Any) -> Any:
        """
        Call a generated endpoint that makes something (a job, an upload, a project) with `key` as
        its Idempotency-Key, and return what it parsed. A transport error or a 502, 503 or 504 is
        retried once with the same key: the API answers a repeat with what the first request made,
        so a lost answer never makes a second one.

        Raises:
            IdempotencyKeyReusedError: The key came with another request before.
            ApiError: Any other error answer, or the retry's.
        """
        request = endpoint._get_kwargs(idempotency_key=key, **arguments)
        try:
            response = self.http.request(**request)
        except httpx2.TransportError:
            response = None
        if response is None or response.status_code in RETRIED_STATUSES:
            time.sleep(RETRY_PAUSE_SECONDS)
            response = self.http.request(**request)
        if response.status_code >= 400:
            error = error_from(response.status_code, response.content, response.headers)
            if isinstance(error, IdempotencyKeyReusedError):
                error.key = key
            raise error
        return self.parsed(endpoint, response)

    def artifact(self, artifact_id: uuid.UUID | str) -> Artifact:
        return self.call(
            get_artifact_artifacts_artifact_id_get, artifact_id=uuid.UUID(str(artifact_id))
        )

    def fetch(self, artifact_id: uuid.UUID | str) -> bytes:
        """The bytes of a stored file, downloaded from its signed URL."""
        response = self.files.get(self.artifact(artifact_id).download_url)
        if response.status_code >= 400:
            raise error_from(response.status_code, response.content, response.headers)
        return response.content

    def upload(
        self,
        data: bytes,
        media_type: str = "application/octet-stream",
        file_name: str | None = None,
        key: str | None = None,
    ) -> Artifact:
        """
        Upload bytes through a signed URL and return the artifact they became. The upload is asked
        for with `key` (a fresh one without it), so a retry answers the same upload; the bytes'
        PUT is retried once on a transport error, as a PUT may be.
        """
        # Its size reserves no more of the storage budget than the file takes.
        asked = UploadRequest(size_bytes=len(data), file_name=file_name)
        signed = self.make(request_upload_uploads_post, key or new_key(), body=asked)
        headers = signed.headers.to_dict()
        try:
            response = self.files.put(signed.url, content=data, headers=headers)
        except httpx2.TransportError:
            time.sleep(RETRY_PAUSE_SECONDS)
            response = self.files.put(signed.url, content=data, headers=headers)
        if response.status_code >= 400:
            raise error_from(response.status_code, response.content, response.headers)
        done = UploadDone(sha256=hashlib.sha256(data).hexdigest(), media_type=media_type)
        return self.call(
            complete_upload_uploads_upload_id_complete_post, upload_id=signed.upload_id, body=done
        )

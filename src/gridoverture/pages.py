# SPDX-License-Identifier: AGPL-3.0-or-later
"""
The API's lists, a page at a time: the projects, a project's versions and the jobs come newest
first, at most `limit` per page, and an answer with more after it carries
`Link: <?limit=N&before=CURSOR>; rel="next"`. The iterator follows it until a page comes without
one. The Link is taken for its cursor only and sent again through the same route, so it is
relative to the path called, whatever the base URL; one that names another host or path is
refused, so that the token never goes anywhere but the API.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Iterator
from typing import TYPE_CHECKING, Any, TypeVar
from urllib.parse import parse_qs, urlsplit

import httpx2

from .errors import TooManyResultsError, UnexpectedAnswerError

if TYPE_CHECKING:
    from ._api import Api

T = TypeVar("T")
MAX_LIMIT = 200  # the most a page holds, as the API takes it
# one link of a Link header: its target, then its parameters up to the next link
LINK = re.compile(r"<([^>]*)>([^<]*)")
REL_NEXT = re.compile(r';\s*rel\s*=\s*"?([^";,]*)"?', re.IGNORECASE)


def checked_limit(limit: int | None) -> int | None:
    """`limit` as the API takes it, 1 to 200; ValueError for any other number."""
    if limit is not None and (isinstance(limit, bool) or not 1 <= limit <= MAX_LIMIT):
        raise ValueError(f"limit is 1 to {MAX_LIMIT}, not {limit!r}")
    return limit


def next_cursor(response: httpx2.Response) -> str | None:
    """
    The cursor of the page after this answer's, from its Link rel="next"; None on the last page.

    Raises:
        UnexpectedAnswerError: A Link that has no rel="next" target the SDK can follow: no
            `<...>`, a target on another host or path, or no single `before` in it.
    """
    header = response.headers.get("link")
    if header is None:
        return None
    links = LINK.findall(header)
    if not links:
        raise UnexpectedAnswerError(f"a Link header with no <target>: {header!r}")
    following = [
        target
        for target, parameters in links
        if any(rel.lower() == "next" for rel in REL_NEXT.findall(parameters))
    ]
    if not following:
        return None
    target = urlsplit(following[0])
    called = response.request.url
    if (target.scheme or target.netloc) and (
        target.scheme != called.scheme or target.netloc != called.netloc.decode()
    ):
        raise UnexpectedAnswerError(f"the next page is on another host: {following[0]!r}")
    if target.path and target.path != called.path:
        raise UnexpectedAnswerError(f"the next page is another path: {following[0]!r}")
    cursors = parse_qs(target.query).get("before", [])
    if len(cursors) != 1 or not cursors[0]:
        raise UnexpectedAnswerError(f"the next page has no single cursor: {following[0]!r}")
    return cursors[0]


def paged(
    api: Api,
    endpoint: Any,
    build: Callable[[Any], T],
    limit: int | None = None,
    **arguments: Any,
) -> Iterator[T]:
    """
    Every row of a list route, built by `build`. The first page is read at once, so that a refusal
    raises at the call; each next one only when the one before it is used up, and an error answer
    then raises where it comes, after the rows of the pages before it.
    """
    if limit is not None:
        arguments["limit"] = limit
    first = api.send(endpoint, **arguments)
    return following(api, endpoint, build, first, arguments)


def following(
    api: Api,
    endpoint: Any,
    build: Callable[[Any], T],
    response: httpx2.Response,
    arguments: dict[str, Any],
) -> Iterator[T]:
    """The rows of `response`'s page and of every page after it."""
    seen: set[str] = set()
    while True:
        for body in api.parsed(endpoint, response):
            yield build(body)
        cursor = next_cursor(response)
        if cursor is None:
            return
        if cursor in seen:  # an API that hands the same page again would never end
            raise UnexpectedAnswerError(f"the next page's cursor came before: {cursor!r}")
        seen.add(cursor)
        arguments = {**arguments, "before": cursor}
        response = api.send(endpoint, **arguments)


def collected(rows: Iterable[T], max_items: int) -> list[T]:
    """
    The rows in a list, at most `max_items` of them.

    Raises:
        TooManyResultsError: More rows follow the first `max_items`: none is dropped silently.
    """
    if isinstance(max_items, bool) or not isinstance(max_items, int) or max_items < 1:
        raise ValueError(f"max_items is a whole number of at least 1, not {max_items!r}")
    found: list[T] = []
    for row in rows:
        if len(found) == max_items:
            raise TooManyResultsError(max_items)
        found.append(row)
    return found

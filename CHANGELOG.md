# Changelog

Every release of `gridoverture`, newest first, and the platform version whose public API it
speaks. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions
follow [semantic versioning](https://semver.org).

## [Unreleased]

## [0.3.1] - 2026-12-13

### Fixed

- `IdempotencyKeyReusedError.key` and `StoredFile`'s fields have docstrings, so documentation
  tools, the platform's Python reference among them, document every public name. A test now
  fails when an exported class's public attribute or method has none.
- The reference says `go.CONTRACT` is `"1.1.0"`, the contract this release implements.

## [0.3.0] - 2026-12-13

Implements API contract 1.1.0, from the platform's public API at
`2d6d8442436aab7b6ab10bee777cc713084f2f7a` (GO-918).

### What changes for you

- **Breaking:** `client.projects.list()`, `project.versions.list()` and `client.jobs.list()` return
  an **iterator**, no longer a list, over **every** row: they follow the API's pages, where before
  they returned the first page only (100 projects or versions, 50 jobs). `len()` and indexing no
  longer work on what they return: use `list_all(max_items=N)`, which returns a list and raises
  `TooManyResultsError` past `N`, or `list(...)` around the iterator.

### Changed

- The lists follow `Link rel="next"` a page at a time, and take `limit`, the rows per page, 1 to
  200. The first page is read at the call; the next ones as the iteration reaches them.
- `versions.latest()` reads one row; `projects.get(name)` stops at the first page that has it.
- An upload sends its size and its file's name, so it reserves no more of the storage budget than
  the file takes.

### Added

- `list_all(max_items)` on projects, versions and jobs.
- `Job.omitted_params`, the fields of `params` left out for their size, and `Job.whole_params()`,
  every field, from `GET /jobs/{job_id}/params`.
- `UnexpectedAnswerError`, for a page's `Link` the SDK cannot follow, and `TooManyResultsError`.
- Every call that makes something (`import_file`, `edit`, `power_flow`, `validate`, `export`,
  `projects.create`) sends an `Idempotency-Key`, fresh each call or the `idempotency_key` given,
  and is retried once with the same key after a transport error or a 502, 503 or 504, so a lost
  answer never queues a second job. A key reused with another request raises
  `IdempotencyKeyReusedError`. Needs API contract 1.1.0, which this release implements.
- Protection (GO-918, the platform's GO-410): the 13 classes of Grid Overture's protection
  vocabulary (ADR 0015), such as `ProtectionDevice` and `DistanceFunction`, are in the class
  hierarchy, and a model's protection objects, in their own namespace, are read with the rest:
  `version.find("ProtectionFunction", "Distance 1")` finds a `DistanceFunction`. The API has no
  protection route of its own: they are read from the version's file.

### Fixed

- `go.CONTRACT` has a docstring of its own, which documentation tools and editors show. Its
  description was only in the docstring of the module that defines it.

## [0.2.0] - 2026-11-25

Implements API contract 1.0.0, from the platform's public API at
`35fb71a36b13d614a07f82e572a97c853065fcbf`.

### Changed

- The client calls the platform's routes under `/v1`, the contract's major. v0.1.0 called them
  unversioned; the platform answers those as deprecated aliases until 2027-05-25.
- The generated client knows `Me.account_kind` and `VersionIn.time_zone`.

### Added

- The API contract: `go.CONTRACT`, the version of the spec the client is generated from. Every
  answer's `Gridoverture-Contract` header is checked: another major raises
  `IncompatibleContractError`, a newer minor works.
- `DeprecatedApiWarning`, from a `Deprecation` or `Sunset` header, with its dates and link.
- `go.__version__`.
- A GitHub Release for every tag, with the wheel and the sdist, whose notes start with
  `Gridoverture-Contract: X.Y.Z`.

## [0.1.0] - 2026-11-25

Speaks the platform's public API at `6ff5bb625c93ab0c35b422ed9c79d786091ca7ed`.

The first release on its own repository.

### Added

- `Client`, through the platform's public gateway with a personal access token, from arguments
  or `GRIDOVERTURE_URL` and `GRIDOVERTURE_TOKEN`.
- Projects: list, get by name or id, create.
- Versions: import a file (PSS/E RAW, MATPOWER, pandapower, VeraGrid, IEEE CDF, CGMES, PowerFactory
  pf2xml) through a signed upload, list, latest, download.
- Model objects read from a version's CGMES file: `Version.objects` and `Version.find`, with the
  CGMES 3.0 class hierarchy.
- Edits into a child version: `SetAttribute`, `AddObject`, `RemoveObject`.
- Studies as jobs with typed settings: power flow, validation, export, each with `Job.wait` and
  `Job.cancel`, and results as tables with `to_pandas()`.
- Errors as exceptions by kind, each with the platform's problem details and request id.
- The low-level client generated from the vendored `spec/openapi.public.json`, with
  `scripts/sync_openapi.py` and the `sync-openapi` workflow to take a newer one.

[Unreleased]: https://github.com/Grid-Overture/gridoverture-sdk/compare/v0.3.1...HEAD
[0.3.1]: https://github.com/Grid-Overture/gridoverture-sdk/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/Grid-Overture/gridoverture-sdk/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Grid-Overture/gridoverture-sdk/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Grid-Overture/gridoverture-sdk/releases/tag/v0.1.0

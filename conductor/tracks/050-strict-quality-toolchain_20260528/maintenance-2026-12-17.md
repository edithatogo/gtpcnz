# Inbox and dependency maintenance — 17 December 2026

## Scope

The integration collects the reviewed changes from PRs #135, #136, #137, #139,
#142, #143, #149 and #154, together with the Pages concurrency repair in #230.
It keeps registry parsing cached only while the source bytes match, reuses one
holdout-comparison tuple per CLI invocation, uses defusedxml for workbook XML,
reaps the Dash smoke-test child process after a forced shutdown, and binds the
local development server to loopback. Parsing, conversion, clamp and regression
tests accompany those changes. Production Gunicorn retains its explicit bind.

Pages builds receive a separate concurrency group for each PR; deployments
remain serialized. Required checks, coverage thresholds and audit enforcement
are retained. Public inputs, model calculations and public-benchmark,
calibration-readiness, precision and causal claim boundaries are preserved.

## Dependency qualification

The manifest removes the unused optional orjson accelerator and declares
`defusedxml>=0.7.1,<0.8`. The existing standard JSON fallback passed a focused
native smoke check. The uv resolution retains the patched filelock 4.3.0 from
#227. Pixi's resolver updated vulnerable PyPI packages and necessary consumers,
including Streamlit and Pillow; Conda package records were unchanged.

- `uv lock --check`: passed.
- Pixi 0.84.1 `lock --check`: passed after the final generation.
- The exact uv graph audit: no known vulnerabilities reported.
- An audit of all 200 unique name/version pairs in the final cross-platform
  Pixi PyPI graph: no known vulnerabilities reported, exit 0.
- No advisory exclusions were added.

The qualified Git blob IDs are:

| File | Git blob |
|---|---|
| `pyproject.toml` | `7f883ba64fbba2d870718889300e79b0b042ce48` |
| `uv.lock` | `6c7b0c2e0a72d71197cbdd39d9c20111c1383e30` |
| `pixi.lock` | `ce249a67704dd4d6743bb22ca08a46150288751a` |

## Source and test evidence

Ruff passed on the combined source. Before the final dependency refresh,
68 focused tests passed on Python 3.11.18, covering source transforms, policy
parsing, cache refresh and revalidation, holdout reuse, process cleanup, runtime,
Dash service and browser contracts. The two CSV test fixtures were subsequently
adjusted to close their files before reopening them, supporting Windows.

AST comparison confirmed 98 formatting-only files in #139 had no semantic
changes. The integrated source and tests were compared with the reviewed PR
heads; the additional CSV fixture adjustment was reviewed separately. A second
review of the semantic changes and Pages concurrency found no new issue.

A full native test attempt exited 137 when the execution environment was
interrupted; it is not recorded as a pass. This note records pre-publication
evidence. The exact integration head still requires the hosted test/render,
quality, Pages, privacy and other configured checks before merge.

## Closeout

Keep the source branches available. Once the integration has merged, verify its
changes in main and close the superseded PRs. Record final hosted check and merge
receipts on the integration PR and in the task report; do not substitute this
maintenance note for those checks.

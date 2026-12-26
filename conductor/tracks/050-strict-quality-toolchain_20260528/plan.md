- [x] Add a `basedpyright` strict config and decide the exact checked package surface.
- [x] Keep `mypy --strict` as a secondary gate until basedpyright has matched or exceeded it on this repo.
- [x] Add `ty check` as a non-blocking scheduled/manual canary.
- [x] Add `ruff` config and wire `ruff check` into local and CI gates.
- [x] Add coverage tooling and enforce at least `--cov-fail-under=90` for the model package, or document a ratchet if the first strict run falls short.
- [x] Add property-based tests using Hypothesis for contracts, registries, clamps, seeded stochastic paths, and engine invariants.
- [x] Add mutation testing with `mutmut` or equivalent for pure calculation and engine modules.
- [x] Add Scalene as a profiling dependency or tool command, then run and record a baseline profile for Streamlit-free calculation paths.
- [x] Add Renovate config and decide whether activation is via GitHub App or scheduled workflow.
- [x] Add `pip-audit` and CodeQL to CI.
- [x] Turn on or document GitHub security settings: Dependabot security updates, secret scanning where available, code scanning, branch rulesets, and required checks.
- [x] Update `scripts/dev_check.py` so local checks match the blocking CI gates.
- [x] Re-run full local gates and record the resulting quality score in Conductor state.

## Dependency-security maintenance — 13 November 2026

- [x] Reproduce the Python 3.11 dependency-audit failure and update the locked vulnerable packages without suppressing advisories.
- [x] Resolve Streamlit AppTest entrypoints from the repository root so the upgraded runtime locates both applications correctly.
- [x] Verify the frozen Python 3.11 environment, full test suite, static checks and dependency audit; record evidence in `maintenance-2026-11-13.md` (346 tests passed; dependency audit reported no known vulnerabilities).
- [ ] Observe passing required GitHub checks, merge the remediation PR and verify its feature branch is pruned.

## Conflict observer follow-up — 26 December 2026

- [~] Restore the read-only conflict check for [issue 147](https://github.com/edithatogo/gtpcnz/issues/147)
  using completion of `CI`. Keep scheduled, manual and default-branch checks
  in place. No change to calibration, publishing or branch protection.
- [ ] Confirm a hosted check on the candidate and verify both default-branch
  and CI completion runs after integration.

## Inbox and dependency maintenance — 17 December 2026

- [x] Review the waiting pull requests and combine their useful changes on the current base, preserving the source branches.
- [x] Repair the cache, comparison reuse and test/check blockers; record focused test results and source-head comparisons in `maintenance-2026-12-17.md`.
- [x] Regenerate the uv and Pixi locks and audit both resolved graphs without advisory exclusions.
- [~] Qualify the integration through the required hosted checks. After merge, verify the retained changes in main before closing superseded pull requests.

from __future__ import annotations

import json

import pytest

from models.primarycare_model.calibration import public_holdout_validation
from models.primarycare_model.calibration.public_holdout_validation import PublicHoldoutComparison


def _failed_comparison() -> PublicHoldoutComparison:
    return PublicHoldoutComparison(
        gate_id="CAL-G-003",
        validation_family="synthetic",
        predictor_id="synthetic",
        stratifier="example",
        group="example",
        observations=1,
        mean_absolute_error=0.2,
        max_absolute_error=0.2,
        max_error_tolerance=0.1,
        tolerance_gap=0.1,
        failing_groups=("example",),
        failing_observations=(),
        status="comparison_failed",
        claim_status="calibration_readiness_only",
        interpretation_note="Synthetic regression fixture",
        next_data_model_requirement="Synthetic regression fixture",
    )


@pytest.mark.parametrize("as_json", [False, True])
def test_require_pass_reuses_the_same_comparisons(
    as_json: bool, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    comparison = _failed_comparison()
    calls = 0

    def build_comparisons() -> tuple[PublicHoldoutComparison, ...]:
        nonlocal calls
        calls += 1
        return (comparison,)

    monkeypatch.setattr(public_holdout_validation, "build_public_holdout_comparisons", build_comparisons)
    args = ["--require-pass", "--json"] if as_json else ["--require-pass"]

    assert public_holdout_validation.main(args) == 1

    assert calls == 1
    output = capsys.readouterr()
    assert "CAL-G-003: synthetic" in output.err
    assert "exceeds tolerance=0.1" in output.err
    if as_json:
        payload = json.loads(output.out)
        assert payload["rows"][0]["status"] == "comparison_failed"
        assert "calibration_readiness_only" in payload["claim_boundary"]
    else:
        assert "status=comparison_failed" in output.out


def test_empty_supplied_comparisons_do_not_trigger_recalculation(monkeypatch: pytest.MonkeyPatch) -> None:
    def unexpected_build() -> tuple[PublicHoldoutComparison, ...]:
        raise AssertionError("Explicit comparisons must not be rebuilt")

    monkeypatch.setattr(public_holdout_validation, "build_public_holdout_comparisons", unexpected_build)

    assert public_holdout_validation.holdout_gate_blockers("CAL-G-003", comparisons=()) == ()
    assert json.loads(public_holdout_validation.public_holdout_comparisons_as_json(comparisons=()))["rows"] == []

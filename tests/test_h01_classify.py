"""Tests for the P7 result classes with the R2(b) downgrade (synthetic; no data access)."""

from __future__ import annotations

import itertools
import math
import warnings
from collections.abc import Callable
from typing import Any

import pytest

from scripts.h01 import classify, config, regime
from scripts.h01.classify import (
    EXPLORATORY,
    FLAG_CIRCULARITY,
    FLAG_CONTEXT_ONLY,
    FLAG_MERRA2_DEPENDENT_SPAN,
    REASON_NO_BY,
    REASON_NOT_EVALUABLE,
    REASON_OVERLAP,
    REASON_REGIME,
    REASON_SIGN,
    REASON_TEMPORAL,
    REASON_TOO_FEW_BLOCKS,
    REASON_TOO_FEW_ELIGIBLE,
    REPLICATED_DESCRIPTIVE,
    SENSITIVITY_LABELS,
    UNSUPPORTED,
    ClassifiedResult,
    FoldEvidence,
    SensitivityComparison,
    SensitivityEstimate,
    classify_stratum,
)
from scripts.h01.regime import EL_NINO, LA_NINA, NOT_EVALUABLE_QUALIFIER, PhaseCheck, RegimeOutcome

NAN = math.nan
RANK = {UNSUPPORTED: 0, EXPLORATORY: 1, REPLICATED_DESCRIPTIVE: 2}
MISSING = SensitivityEstimate(NAN, NAN, NAN)
_AUTO: Any = object()


def _est(r: float, half: float = 0.2) -> SensitivityEstimate:
    return SensitivityEstimate(r, max(-1.0, r - half), min(1.0, r + half))


def _regime(
    full_r: float, *, downgrade: bool = False, not_evaluable: bool = False
) -> RegimeOutcome:
    el_nino = PhaseCheck(EL_NINO, 10, full_r, -full_r if downgrade else full_r)
    la_nina = (
        PhaseCheck(LA_NINA, 7, full_r, NAN)
        if not_evaluable
        else PhaseCheck(LA_NINA, 11, full_r, full_r)
    )
    return RegimeOutcome(full_r, (el_nino, la_nina))


def _fold(
    fold_id: str = "T1", *, r: float = 0.5, regime_outcome: Any = _AUTO, **changes: Any
) -> FoldEvidence:
    fields: dict[str, Any] = {
        "fold_id": fold_id,
        "supported": True,
        "unsupported_reasons": (),
        "r": r,
        "lower": r - 0.2,
        "upper": r + 0.2,
        "by_rejected": True,
        "source": _est(r - 0.05),
        "crosswalks": (_est(r - 0.02), _est(r - 0.04)),
    }
    fields.update(changes)
    fields["regime"] = _regime(r) if regime_outcome is _AUTO else regime_outcome
    return FoldEvidence(**fields)


def _unsupported(fold_id: str, *reasons: str, **changes: Any) -> FoldEvidence:
    fields: dict[str, Any] = {
        "supported": False,
        "unsupported_reasons": reasons,
        "r": NAN,
        "by_rejected": False,
        "source": MISSING,
        "crosswalks": (MISSING, MISSING),
        "regime_outcome": None,
    }
    fields.update(changes)
    return _fold(fold_id, **fields)


def _classify(t1: FoldEvidence, t2: FoldEvidence, basin_id: str = "NA") -> ClassifiedResult:
    return classify_stratum(basin_id, "JJA", "U200-U850", t1, t2)


def _pair(
    fold_id: str, position: int, estimate: SensitivityEstimate, r: float, lower: float, upper: float
) -> tuple[FoldEvidence, FoldEvidence]:
    """Both folds share one reference; only ``fold_id`` perturbs one sensitivity."""
    folds = []
    for f in ("T1", "T2"):
        estimates = [SensitivityEstimate(r, lower, upper)] * len(SENSITIVITY_LABELS)
        if f == fold_id:
            estimates[position] = estimate
        folds.append(
            _fold(
                f,
                r=r,
                lower=lower,
                upper=upper,
                source=estimates[0],
                crosswalks=(estimates[1], estimates[2]),
            )
        )
    return folds[0], folds[1]


# --- constants and support -------------------------------------------------------------------


def test_constants_follow_the_frozen_configuration() -> None:
    assert (UNSUPPORTED, EXPLORATORY, REPLICATED_DESCRIPTIVE) == config.RESULT_CLASSES
    assert classify.OUTER_FOLD_IDS == ("T1", "T2")
    assert classify.SENSITIVITY_CROSSWALKS == ("centroid", "full-containment")
    assert SENSITIVITY_LABELS == (
        "MERRA-2 source",
        "centroid crosswalk",
        "full-containment crosswalk",
    )
    assert classify.SENSITIVITY_TOLERANCES == (0.15, 0.15, 0.15)
    assert REASON_TOO_FEW_ELIGIBLE == "fewer than 12 eligible season-years"
    assert REASON_TOO_FEW_BLOCKS == "fewer than 10 effective blocks"
    assert REASON_TEMPORAL == "temporal difference exceeds 0.20"


def test_merra2_dependent_span_flag_follows_the_frozen_span() -> None:
    assert config.MERRA2_DEPENDENT_SPAN == ((1982, 1), (2006, 3))
    assert classify.MERRA2_DEPENDENT_FOLDS == ("T1",)
    assert FLAG_MERRA2_DEPENDENT_SPAN == (
        "MERRA-2 dependent span: OISST-forced through 2006-03; boundary-lineage break at 2006-04"
    )
    assert classify._next_month((2006, 12)) == (2007, 1)


@pytest.mark.parametrize(
    ("count", "evaluable", "expected"),
    [
        (14, True, ()),
        (12, True, ()),
        (11, True, (REASON_TOO_FEW_ELIGIBLE,)),
        (10, True, (REASON_TOO_FEW_ELIGIBLE,)),
        (9, True, (REASON_TOO_FEW_ELIGIBLE, REASON_TOO_FEW_BLOCKS)),
        (13, False, (REASON_NOT_EVALUABLE,)),
        (0, False, (REASON_TOO_FEW_ELIGIBLE, REASON_TOO_FEW_BLOCKS, REASON_NOT_EVALUABLE)),
    ],
)
def test_support_reasons(count: int, evaluable: bool, expected: tuple[str, ...]) -> None:
    assert classify.support_reasons(count, count, evaluable) == expected


@pytest.mark.parametrize(("eligible", "blocks"), [(-1, 10), (12, -1)])
def test_support_reasons_rejects_negative_counts(eligible: int, blocks: int) -> None:
    with pytest.raises(ValueError, match="non-negative"):
        classify.support_reasons(eligible, blocks, True)


@pytest.mark.parametrize(("eligible", "blocks"), [(13, 11), (11, 13)])
def test_support_reasons_rejects_a_calendar_count(eligible: int, blocks: int) -> None:
    # The P2 calendar count (13) is not the post-abstention count; mixing them
    # would let a fold with 11 usable season-years pass the 12 floor.
    with pytest.raises(ValueError, match="both are the post-abstention count"):
        classify.support_reasons(eligible, blocks, True)


# --- rule 3: replicated descriptive ----------------------------------------------------------


def test_replicated_descriptive_when_every_condition_holds() -> None:
    result = classify_stratum("NA", "DJF", "V200-V850", _fold("T1"), _fold("T2", r=0.4))
    assert result == ClassifiedResult(
        basin_id="NA",
        season="DJF",
        component="V200-V850",
        result_class=REPLICATED_DESCRIPTIVE,
        reasons=(),
        qualifiers=(),
        flags=(FLAG_CONTEXT_ONLY,),
        temporal_difference=result.temporal_difference,
        fisher_z_difference=result.fisher_z_difference,
        sensitivity_comparisons=result.sensitivity_comparisons,
    )
    assert result.temporal_difference == pytest.approx(0.1)
    assert result.fisher_z_difference == pytest.approx(math.atanh(0.5) - math.atanh(0.4))


def test_replicated_descriptive_with_negative_correlations() -> None:
    result = _classify(_fold("T1", r=-0.5), _fold("T2", r=-0.6))
    assert result.result_class == REPLICATED_DESCRIPTIVE


@pytest.mark.parametrize("basin_id", config.REPORTING_BASIN_IDS)
def test_flags(basin_id: str) -> None:
    flags = _classify(_fold("T1"), _fold("T2"), basin_id).flags
    if basin_id in ("ENP", "SP"):
        assert flags == (FLAG_CIRCULARITY, FLAG_CONTEXT_ONLY)
    else:
        assert flags == (FLAG_CONTEXT_ONLY,)


def test_flags_are_attached_to_every_class() -> None:
    result = _classify(_unsupported("T1", REASON_TOO_FEW_ELIGIBLE), _fold("T2"), "SP")
    assert result.result_class == UNSUPPORTED
    assert result.flags == (FLAG_CIRCULARITY, FLAG_CONTEXT_ONLY)


# --- rule 1: unsupported folds ---------------------------------------------------------------


def test_unsupported_t1() -> None:
    result = _classify(_unsupported("T1", REASON_TOO_FEW_ELIGIBLE), _fold("T2"))
    assert result.result_class == UNSUPPORTED
    assert result.reasons == ("T1: fewer than 12 eligible season-years",)
    assert math.isnan(result.fisher_z_difference)
    assert math.isnan(result.temporal_difference)


def test_unsupported_t2_lists_every_reason() -> None:
    t2 = _unsupported("T2", REASON_TOO_FEW_BLOCKS, REASON_NOT_EVALUABLE)
    result = _classify(_fold("T1"), t2)
    assert result.result_class == UNSUPPORTED
    assert result.reasons == (
        "T2: fewer than 10 effective blocks",
        "T2: fold not evaluable",
    )


def test_unsupported_in_both_folds() -> None:
    t1 = _unsupported("T1", REASON_TOO_FEW_ELIGIBLE)
    t2 = _unsupported("T2", REASON_NOT_EVALUABLE)
    result = _classify(t1, t2)
    assert result.reasons == ("T1: fewer than 12 eligible season-years", "T2: fold not evaluable")


def test_unsupported_fold_wins_even_with_a_by_rejection_and_finite_estimate() -> None:
    t1 = _unsupported(
        "T1", REASON_TOO_FEW_ELIGIBLE, r=0.5, by_rejected=True, regime_outcome=_regime(0.5)
    )
    result = _classify(t1, _fold("T2"))
    assert result.result_class == UNSUPPORTED
    assert result.fisher_z_difference == 0.0


# --- rule 2: no BY survivor ------------------------------------------------------------------


def test_no_by_survivor_is_unsupported() -> None:
    result = _classify(_fold("T1", by_rejected=False), _fold("T2", by_rejected=False))
    assert result.result_class == UNSUPPORTED
    assert result.reasons == (REASON_NO_BY,)


# --- rule 4: exploratory, one failed condition at a time --------------------------------------


@pytest.mark.parametrize("fold_id", ["T1", "T2"])
def test_by_survived_in_one_fold_only(fold_id: str) -> None:
    folds = {f: _fold(f, by_rejected=f != fold_id) for f in ("T1", "T2")}
    result = _classify(folds["T1"], folds["T2"])
    assert result.result_class == EXPLORATORY
    assert result.reasons == (f"{fold_id}: BY not survived",)


def test_sign_must_match_between_folds() -> None:
    t1 = _fold("T1", r=0.1, lower=-0.1, upper=0.3)
    t2 = _fold("T2", r=-0.05, lower=-0.25, upper=0.15)
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (REASON_SIGN,)


def test_zero_correlation_has_no_sign() -> None:
    t1 = _fold("T1", r=0.1, lower=-0.1, upper=0.3)
    t2 = _fold("T2", r=0.0, lower=-0.25, upper=0.15)
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (
        REASON_SIGN,
        *(f"T2: {label} sign does not match" for label in SENSITIVITY_LABELS),
    )


def test_intervals_must_overlap_between_folds() -> None:
    t1 = _fold("T1", r=0.5, lower=0.45, upper=0.55)
    t2 = _fold("T2", r=0.65, lower=0.56, upper=0.74)
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (REASON_OVERLAP,)


def test_touching_intervals_overlap() -> None:
    t1 = _fold("T1", r=0.5, lower=0.45, upper=0.55)
    t2 = _fold("T2", r=0.65, lower=0.55, upper=0.74)
    assert _classify(t1, t2).result_class == REPLICATED_DESCRIPTIVE


def test_temporal_difference_beyond_tolerance() -> None:
    result = _classify(_fold("T1", r=0.3), _fold("T2", r=0.55))
    assert result.result_class == EXPLORATORY
    assert result.reasons == (REASON_TEMPORAL,)
    assert result.temporal_difference == pytest.approx(0.25)


def test_temporal_difference_exactly_at_tolerance() -> None:
    assert abs(0.5 - 0.3) == config.TEMPORAL_TOLERANCE
    result = _classify(_fold("T1", r=0.5), _fold("T2", r=0.3))
    assert result.result_class == REPLICATED_DESCRIPTIVE


# --- rule 4: every sensitivity, across paths, one failed condition at a time ------------------

_FOLDS = pytest.mark.parametrize("fold_id", ["T1", "T2"])
_POSITIONS = pytest.mark.parametrize("position", range(len(SENSITIVITY_LABELS)))


@_FOLDS
@_POSITIONS
@pytest.mark.parametrize(("r_sensitivity", "exceeds"), [(0.15, False), (0.14, True)])
def test_sensitivity_difference(
    fold_id: str, position: int, r_sensitivity: float, exceeds: bool
) -> None:
    assert abs(0.3 - 0.15) == classify.SENSITIVITY_TOLERANCES[position]
    t1, t2 = _pair(fold_id, position, _est(r_sensitivity), 0.3, 0.1, 0.5)
    result = _classify(t1, t2)
    if not exceeds:
        assert result.result_class == REPLICATED_DESCRIPTIVE
    else:
        label = SENSITIVITY_LABELS[position]
        assert result.result_class == EXPLORATORY
        assert result.reasons == (f"{fold_id}: {label} difference exceeds 0.15",)


@_FOLDS
@_POSITIONS
@pytest.mark.parametrize("r_sensitivity", [-0.07, 0.0])
def test_sensitivity_sign_must_match(fold_id: str, position: int, r_sensitivity: float) -> None:
    # Within tolerance (|0.07 - (-0.07)| = 0.14) and overlapping, but the sign differs.
    estimate = SensitivityEstimate(r_sensitivity, -0.25, 0.1)
    t1, t2 = _pair(fold_id, position, estimate, 0.07, -0.1, 0.25)
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (f"{fold_id}: {SENSITIVITY_LABELS[position]} sign does not match",)


@_FOLDS
@_POSITIONS
@pytest.mark.parametrize(("upper", "overlaps"), [(0.54, False), (0.55, True)])
def test_sensitivity_intervals_must_overlap(
    fold_id: str, position: int, upper: float, overlaps: bool
) -> None:
    # Same sign and within tolerance (|0.62 - 0.48| = 0.14), with disjoint or touching intervals.
    estimate = SensitivityEstimate(0.48, 0.38, upper)
    t1, t2 = _pair(fold_id, position, estimate, 0.62, 0.55, 0.68)
    result = _classify(t1, t2)
    if overlaps:
        assert result.result_class == REPLICATED_DESCRIPTIVE
    else:
        label = SENSITIVITY_LABELS[position]
        assert result.result_class == EXPLORATORY
        assert result.reasons == (f"{fold_id}: {label} intervals do not overlap",)


@_FOLDS
@_POSITIONS
@pytest.mark.parametrize(
    "estimate",
    [MISSING, SensitivityEstimate(0.3, NAN, NAN), SensitivityEstimate(NAN, 0.1, 0.5)],
)
def test_sensitivity_not_available(
    fold_id: str, position: int, estimate: SensitivityEstimate
) -> None:
    t1, t2 = _pair(fold_id, position, estimate, 0.3, 0.1, 0.5)
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    label = SENSITIVITY_LABELS[position]
    assert result.reasons == (f"{fold_id}: {label} estimate not available",)


def test_every_failed_condition_is_listed_in_order() -> None:
    t1 = _fold(
        "T1",
        r=0.6,
        lower=0.5,
        upper=0.7,
        source=SensitivityEstimate(0.3, 0.2, 0.4),
        crosswalks=(MISSING, SensitivityEstimate(0.4, 0.3, 0.5)),
    )
    t2 = _fold(
        "T2",
        r=-0.1,
        lower=-0.3,
        upper=0.1,
        by_rejected=False,
        source=MISSING,
        crosswalks=(SensitivityEstimate(0.06, -0.1, 0.2), SensitivityEstimate(-0.1, -0.3, 0.1)),
        regime_outcome=_regime(-0.1, downgrade=True),
    )
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (
        "T2: BY not survived",
        REASON_SIGN,
        REASON_OVERLAP,
        REASON_TEMPORAL,
        "T1: MERRA-2 source intervals do not overlap",
        "T1: MERRA-2 source difference exceeds 0.15",
        "T1: centroid crosswalk estimate not available",
        "T1: full-containment crosswalk difference exceeds 0.15",
        "T2: MERRA-2 source estimate not available",
        "T2: centroid crosswalk sign does not match",
        "T2: centroid crosswalk difference exceeds 0.15",
    )
    assert REASON_REGIME not in result.reasons


# --- source and crosswalk reporting (raw difference with Fisher z alongside) ------------------


def test_sensitivity_comparisons_report_raw_and_fisher_z_differences() -> None:
    t1 = _fold("T1", r=0.5, source=_est(0.38), crosswalks=(_est(0.47), _est(0.52)))
    t2 = _fold("T2", r=-0.4, source=_est(-0.3), crosswalks=(_est(-0.41), MISSING))
    comparisons = _classify(t1, t2).sensitivity_comparisons
    pairs = [("T1", 0.5, 0.38), ("T1", 0.5, 0.47), ("T1", 0.5, 0.52)]
    pairs += [("T2", -0.4, -0.3), ("T2", -0.4, -0.41)]
    assert [(c.fold_id, c.sensitivity) for c in comparisons] == [
        (fold_id, label) for fold_id in ("T1", "T2") for label in SENSITIVITY_LABELS
    ]
    for comparison, (fold_id, r_ref, r_sens) in zip(comparisons, pairs):
        assert comparison.fold_id == fold_id
        assert (comparison.r_reference, comparison.r_sensitivity) == (r_ref, r_sens)
        assert comparison.difference == abs(r_ref - r_sens)
        assert comparison.fisher_z_difference == pytest.approx(
            math.atanh(r_ref) - math.atanh(r_sens)
        )
    missing = comparisons[-1]
    assert math.isnan(missing.r_sensitivity)
    assert math.isnan(missing.difference)
    assert math.isnan(missing.fisher_z_difference)


def test_every_t1_merra2_comparison_carries_the_dependent_span_flag() -> None:
    comparisons = _classify(_fold("T1"), _fold("T2")).sensitivity_comparisons
    flagged = [(c.fold_id, c.sensitivity) for c in comparisons if c.flags]
    assert flagged == [("T1", "MERRA-2 source")]
    assert comparisons[0].flags == (FLAG_MERRA2_DEPENDENT_SPAN,)


def test_unsupported_result_still_reports_its_comparisons() -> None:
    result = _classify(_unsupported("T1", REASON_TOO_FEW_ELIGIBLE), _fold("T2"))
    assert len(result.sensitivity_comparisons) == 2 * len(SENSITIVITY_LABELS)
    t1_source = result.sensitivity_comparisons[0]
    assert t1_source == SensitivityComparison(
        fold_id="T1",
        sensitivity="MERRA-2 source",
        r_reference=t1_source.r_reference,
        r_sensitivity=t1_source.r_sensitivity,
        difference=t1_source.difference,
        fisher_z_difference=t1_source.fisher_z_difference,
        flags=(FLAG_MERRA2_DEPENDENT_SPAN,),
    )
    assert math.isnan(t1_source.difference)


# --- R2(b) regime downgrade and qualifier ----------------------------------------------------


@pytest.mark.parametrize(("t1_down", "t2_down"), [(True, False), (False, True), (True, True)])
def test_regime_instability_downgrades_replicated(t1_down: bool, t2_down: bool) -> None:
    t1 = _fold("T1", regime_outcome=_regime(0.5, downgrade=t1_down))
    t2 = _fold("T2", regime_outcome=_regime(0.5, downgrade=t2_down))
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (REASON_REGIME,)
    assert result.qualifiers == ()


def test_regime_not_evaluable_adds_a_qualifier_without_downgrade() -> None:
    t1 = _fold("T1", regime_outcome=_regime(0.5, not_evaluable=True))
    result = _classify(t1, _fold("T2"))
    assert result.result_class == REPLICATED_DESCRIPTIVE
    assert result.qualifiers == (NOT_EVALUABLE_QUALIFIER,)


def test_qualifier_appears_once_for_both_folds() -> None:
    t1 = _fold("T1", regime_outcome=_regime(0.5, not_evaluable=True))
    t2 = _fold("T2", regime_outcome=_regime(0.5, not_evaluable=True))
    assert _classify(t1, t2).qualifiers == (NOT_EVALUABLE_QUALIFIER,)


def test_regime_downgrade_and_qualifier_together() -> None:
    t2 = _fold("T2", regime_outcome=_regime(0.5, downgrade=True, not_evaluable=True))
    result = _classify(_fold("T1"), t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (REASON_REGIME,)
    assert result.qualifiers == (NOT_EVALUABLE_QUALIFIER,)


def test_qualifier_from_a_supported_fold_is_reported_for_an_unsupported_result() -> None:
    t2 = _fold("T2", regime_outcome=_regime(0.5, not_evaluable=True))
    result = _classify(_unsupported("T1", REASON_NOT_EVALUABLE), t2)
    assert result.result_class == UNSUPPORTED
    assert result.qualifiers == (NOT_EVALUABLE_QUALIFIER,)


def _nan_regime() -> RegimeOutcome:
    checks = tuple(PhaseCheck(phase, 9, NAN, NAN) for phase in regime.EXCLUDED_PHASES)
    return RegimeOutcome(NAN, checks)


@pytest.mark.parametrize(
    "regime_outcome", [_nan_regime(), _regime(0.5, downgrade=True, not_evaluable=True)]
)
def test_unsupported_fold_regime_never_changes_the_result(regime_outcome: RegimeOutcome) -> None:
    r = regime_outcome.full_r
    with_regime = _unsupported("T1", REASON_NOT_EVALUABLE, r=r, regime_outcome=regime_outcome)
    without = _unsupported("T1", REASON_NOT_EVALUABLE, r=r, regime_outcome=None)
    assert with_regime.regime_not_evaluable
    result = _classify(with_regime, _fold("T2"))
    # repr, because the NaN comparisons are distinct float objects that compare unequal.
    assert repr(result) == repr(_classify(without, _fold("T2")))
    assert result.qualifiers == ()
    assert result.result_class == UNSUPPORTED


def test_regime_does_not_change_an_unsupported_result() -> None:
    t1 = _fold("T1", by_rejected=False, regime_outcome=_regime(0.5, downgrade=True))
    t2 = _fold("T2", by_rejected=False)
    result = _classify(t1, t2)
    assert result.result_class == UNSUPPORTED
    assert result.reasons == (REASON_NO_BY,)


def test_fold_regime_properties() -> None:
    assert not _unsupported("T1", REASON_NOT_EVALUABLE).regime_downgrade
    assert not _unsupported("T1", REASON_NOT_EVALUABLE).regime_not_evaluable
    assert _fold("T1", regime_outcome=_regime(0.5, downgrade=True)).regime_downgrade
    assert _fold("T1", regime_outcome=_regime(0.5, not_evaluable=True)).regime_not_evaluable


# --- never upgraded by any sensitivity --------------------------------------------------------

_Perturb = Callable[[SensitivityEstimate], SensitivityEstimate]
# pylint: disable=invalid-name
_SAME: _Perturb = lambda reference: reference  # noqa: E731
_FAR: _Perturb = lambda reference: _est(reference.r - 0.5)  # noqa: E731
_GONE: _Perturb = lambda reference: MISSING  # noqa: E731
# pylint: enable=invalid-name
_SOURCE_STATES = (_SAME, _FAR, _GONE)
_CROSSWALK_STATES = ((_SAME, _SAME), (_SAME, _FAR), (_GONE, _SAME))
_REGIME_STATES = (False, True)

_PRIMARY_BASES: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {
    "replicated": ({}, {}),
    "sign flip": ({"r": 0.1, "lower": -0.1, "upper": 0.3}, {"r": -0.05, "lower": -0.25}),
    "BY in T1 only": ({}, {"by_rejected": False}),
    "no BY": ({"by_rejected": False}, {"by_rejected": False}),
    "unsupported T2": ({}, {"unsupported": True}),
}


def _with_sensitivities(
    fold_id: str, base: dict[str, Any], source: _Perturb, crosswalk: Any, down: bool
) -> FoldEvidence:
    fields = dict(base)
    if fields.pop("unsupported", False):
        return _unsupported(fold_id, REASON_TOO_FEW_ELIGIBLE, source=source(MISSING))
    r = fields.pop("r", 0.5)
    lower = fields.pop("lower", r - 0.2)
    upper = fields.pop("upper", r + 0.2)
    reference = SensitivityEstimate(r, lower, upper)
    return _fold(
        fold_id,
        r=r,
        lower=lower,
        upper=upper,
        source=source(reference),
        crosswalks=(crosswalk[0](reference), crosswalk[1](reference)),
        regime_outcome=_regime(r, downgrade=down),
        **fields,
    )


@pytest.mark.parametrize("base_name", list(_PRIMARY_BASES))
def test_no_sensitivity_can_upgrade_a_class(base_name: str) -> None:
    base_t1, base_t2 = _PRIMARY_BASES[base_name]
    clean_state = (_SAME, (_SAME, _SAME), False)
    clean = _classify(
        _with_sensitivities("T1", base_t1, *clean_state),
        _with_sensitivities("T2", base_t2, *clean_state),
    ).result_class
    states = list(itertools.product(_SOURCE_STATES, _CROSSWALK_STATES, _REGIME_STATES))
    assert states[0] == clean_state
    for s1, s2 in itertools.product(states, repeat=2):
        result = _classify(
            _with_sensitivities("T1", base_t1, *s1), _with_sensitivities("T2", base_t2, *s2)
        )
        assert result.result_class in config.RESULT_CLASSES
        assert RANK[result.result_class] <= RANK[clean]
        if clean == REPLICATED_DESCRIPTIVE and (s1, s2) != (clean_state, clean_state):
            assert result.result_class == EXPLORATORY
        if clean == UNSUPPORTED:
            assert result.result_class == UNSUPPORTED


# --- Fisher z ---------------------------------------------------------------------------------


def test_fisher_z_difference_at_unit_correlation_is_infinite_without_warnings() -> None:
    t1 = _fold("T1", r=1.0, lower=0.9, upper=1.0)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        result = _classify(t1, _fold("T2", r=0.9, lower=0.8, upper=1.0))
    assert result.fisher_z_difference == math.inf
    assert result.sensitivity_comparisons[0].fisher_z_difference == math.inf
    assert result.result_class == REPLICATED_DESCRIPTIVE


# --- validation -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("basin_id", "season", "component", "match"),
    [
        ("SEP", "DJF", "U200-U850", "not a reporting basin"),
        ("XX", "DJF", "U200-U850", "not a reporting basin"),
        ("NA", "JFM", "U200-U850", "unknown H01 season"),
        ("NA", "DJF", "magnitude", "unknown component"),
    ],
)
def test_invalid_stratum_identity(basin_id: str, season: str, component: str, match: str) -> None:
    with pytest.raises(ValueError, match=match):
        classify_stratum(basin_id, season, component, _fold("T1"), _fold("T2"))


@pytest.mark.parametrize(("first", "second"), [("T2", "T1"), ("T1", "T1")])
def test_fold_order_is_enforced(first: str, second: str) -> None:
    with pytest.raises(ValueError, match="fold evidence must be given in order"):
        _classify(_fold(first), _fold(second))


@pytest.mark.parametrize(
    ("changes", "match"),
    [
        ({"fold_id": "E1"}, "unknown outer fold"),
        ({"unsupported_reasons": (REASON_NOT_EVALUABLE,)}, "supported exactly when"),
        ({"supported": False}, "supported exactly when"),
        ({"r": NAN, "regime_outcome": None}, "a supported fold needs a finite r"),
        ({"lower": NAN}, "a supported fold needs a finite lower"),
        ({"upper": NAN}, "a supported fold needs a finite upper"),
        ({"upper": 1.2}, "upper must lie in"),
        ({"lower": -math.inf}, "lower must lie in"),
        ({"lower": 0.6, "upper": 0.4}, "interval lower 0.6 exceeds upper 0.4"),
        ({"crosswalks": (_est(0.5),)}, "need one crosswalk estimate"),
        ({"crosswalks": (_est(0.5),) * 3}, "need one crosswalk estimate"),
        ({"regime_outcome": None}, "needs its R2\\(b\\) regime outcome"),
        ({"regime_outcome": _regime(0.4)}, "regime full_r 0.4 is not the fold estimate 0.5"),
        ({"regime_outcome": _nan_regime()}, "is not the fold estimate"),
    ],
)
def test_invalid_fold_evidence(changes: dict[str, Any], match: str) -> None:
    with pytest.raises(ValueError, match=match):
        _fold(**{"fold_id": "T1", **changes})


@pytest.mark.parametrize(
    ("values", "match"),
    [
        ((1.2, 0.1, 0.5), "sensitivity r must lie in"),
        ((0.3, -math.inf, 0.5), "sensitivity lower must lie in"),
        ((0.3, 0.1, 1.5), "sensitivity upper must lie in"),
        ((0.3, 0.5, 0.1), "interval lower 0.5 exceeds upper 0.1"),
    ],
)
def test_invalid_sensitivity_estimate(values: tuple[float, float, float], match: str) -> None:
    with pytest.raises(ValueError, match=match):
        SensitivityEstimate(*values)


def test_sensitivity_estimate_availability() -> None:
    assert _est(0.3).available
    assert not MISSING.available
    assert not SensitivityEstimate(0.3, NAN, 0.5).available


def test_unsupported_fold_estimates_are_still_range_checked() -> None:
    with pytest.raises(ValueError, match="r must lie in"):
        _unsupported("T1", REASON_NOT_EVALUABLE, r=-1.5)


def test_unsupported_fold_may_carry_a_matching_or_missing_regime() -> None:
    fold = _unsupported("T1", REASON_NOT_EVALUABLE, regime_outcome=_nan_regime())
    assert fold.regime_not_evaluable
    assert _unsupported("T2", REASON_NOT_EVALUABLE).regime is None


def test_regime_round_off_is_tolerated_but_a_different_estimate_is_not() -> None:
    fold = _fold("T1", regime_outcome=_regime(math.nextafter(0.5, 1.0)))
    assert fold.regime is not None
    with pytest.raises(ValueError, match="is not the fold estimate"):
        _fold("T1", regime_outcome=_regime(0.5 + 1e-9))

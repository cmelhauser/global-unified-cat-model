"""Tests for the P7 result classes with the R2(b) downgrade (synthetic; no data access)."""

from __future__ import annotations

import itertools
import math
import warnings
from typing import Any

import pytest

from scripts.h01 import classify, config, regime
from scripts.h01.classify import (
    EXPLORATORY,
    FLAG_CIRCULARITY,
    FLAG_CONTEXT_ONLY,
    REASON_NO_BY,
    REASON_NOT_EVALUABLE,
    REASON_OVERLAP,
    REASON_REGIME,
    REASON_SIGN,
    REASON_TEMPORAL,
    REASON_TOO_FEW_BLOCKS,
    REASON_TOO_FEW_ELIGIBLE,
    REPLICATED_DESCRIPTIVE,
    UNSUPPORTED,
    ClassifiedResult,
    FoldEvidence,
    classify_stratum,
)
from scripts.h01.regime import EL_NINO, LA_NINA, NOT_EVALUABLE_QUALIFIER, PhaseCheck, RegimeOutcome

NAN = math.nan
RANK = {UNSUPPORTED: 0, EXPLORATORY: 1, REPLICATED_DESCRIPTIVE: 2}
_AUTO: Any = object()


def _regime(
    full_r: float, *, downgrade: bool = False, not_evaluable: bool = False
) -> RegimeOutcome:
    el_nino = (
        PhaseCheck(EL_NINO, 10, -full_r, sign_flip=True)
        if downgrade
        else PhaseCheck(EL_NINO, 10, full_r)
    )
    la_nina = (
        PhaseCheck(LA_NINA, 7, NAN, not_evaluable_reason=regime.REASON_TOO_FEW_REMAINING)
        if not_evaluable
        else PhaseCheck(LA_NINA, 11, full_r)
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
        "source_difference": 0.05,
        "crosswalk_differences": (0.02, 0.04),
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
        "source_difference": NAN,
        "crosswalk_differences": (NAN, NAN),
        "regime_outcome": None,
    }
    fields.update(changes)
    return _fold(fold_id, **fields)


def _classify(t1: FoldEvidence, t2: FoldEvidence, basin_id: str = "NA") -> ClassifiedResult:
    return classify_stratum(basin_id, "JJA", "U200-U850", t1, t2)


# --- constants and support -------------------------------------------------------------------


def test_constants_follow_the_frozen_configuration() -> None:
    assert (UNSUPPORTED, EXPLORATORY, REPLICATED_DESCRIPTIVE) == config.RESULT_CLASSES
    assert classify.OUTER_FOLD_IDS == ("T1", "T2")
    assert classify.SENSITIVITY_CROSSWALKS == ("centroid", "full-containment")
    assert REASON_TOO_FEW_ELIGIBLE == "fewer than 12 eligible season-years"
    assert REASON_TOO_FEW_BLOCKS == "fewer than 10 effective blocks"
    assert REASON_TEMPORAL == "temporal difference exceeds 0.20"


@pytest.mark.parametrize(
    ("eligible", "blocks", "evaluable", "expected"),
    [
        (14, 14, True, ()),
        (12, 10, True, ()),
        (11, 11, True, (REASON_TOO_FEW_ELIGIBLE,)),
        (12, 9, True, (REASON_TOO_FEW_BLOCKS,)),
        (13, 13, False, (REASON_NOT_EVALUABLE,)),
        (0, 0, False, (REASON_TOO_FEW_ELIGIBLE, REASON_TOO_FEW_BLOCKS, REASON_NOT_EVALUABLE)),
    ],
)
def test_support_reasons(
    eligible: int, blocks: int, evaluable: bool, expected: tuple[str, ...]
) -> None:
    assert classify.support_reasons(eligible, blocks, evaluable) == expected


@pytest.mark.parametrize(("eligible", "blocks"), [(-1, 10), (12, -1)])
def test_support_reasons_rejects_negative_counts(eligible: int, blocks: int) -> None:
    with pytest.raises(ValueError, match="non-negative"):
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


@pytest.mark.parametrize("r_t2", [-0.05, 0.0])
def test_sign_must_match(r_t2: float) -> None:
    t1 = _fold("T1", r=0.1, lower=-0.1, upper=0.3)
    t2 = _fold("T2", r=r_t2, lower=-0.25, upper=0.15)
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (REASON_SIGN,)


def test_intervals_must_overlap() -> None:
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


@pytest.mark.parametrize("fold_id", ["T1", "T2"])
@pytest.mark.parametrize(
    ("difference", "expected"),
    [
        (config.SOURCE_TOLERANCE, None),
        (0.16, "{fold}: source difference exceeds 0.15"),
        (NAN, "{fold}: source difference not available"),
    ],
)
def test_source_difference(fold_id: str, difference: float, expected: str | None) -> None:
    folds = {
        f: _fold(f, source_difference=difference if f == fold_id else 0.0) for f in ("T1", "T2")
    }
    result = _classify(folds["T1"], folds["T2"])
    if expected is None:
        assert result.result_class == REPLICATED_DESCRIPTIVE
    else:
        assert result.result_class == EXPLORATORY
        assert result.reasons == (expected.format(fold=fold_id),)


@pytest.mark.parametrize("fold_id", ["T1", "T2"])
@pytest.mark.parametrize("position", [0, 1])
@pytest.mark.parametrize(
    ("difference", "expected"),
    [
        (config.CROSSWALK_TOLERANCE, None),
        (0.2, "{fold}: {variant} crosswalk difference exceeds 0.15"),
        (NAN, "{fold}: {variant} crosswalk difference not available"),
    ],
)
def test_crosswalk_differences(
    fold_id: str, position: int, difference: float, expected: str | None
) -> None:
    differences = [0.0, 0.0]
    differences[position] = difference
    folds = {
        f: _fold(f, crosswalk_differences=tuple(differences) if f == fold_id else (0.0, 0.0))
        for f in ("T1", "T2")
    }
    result = _classify(folds["T1"], folds["T2"])
    if expected is None:
        assert result.result_class == REPLICATED_DESCRIPTIVE
    else:
        variant = classify.SENSITIVITY_CROSSWALKS[position]
        assert result.result_class == EXPLORATORY
        assert result.reasons == (expected.format(fold=fold_id, variant=variant),)


def test_every_failed_condition_is_listed_in_order() -> None:
    t1 = _fold(
        "T1",
        r=0.6,
        lower=0.5,
        upper=0.7,
        source_difference=0.3,
        crosswalk_differences=(NAN, 0.2),
    )
    t2 = _fold(
        "T2",
        r=-0.1,
        lower=-0.3,
        upper=0.1,
        by_rejected=False,
        source_difference=NAN,
        crosswalk_differences=(0.16, 0.0),
        regime_outcome=_regime(-0.1, downgrade=True),
    )
    result = _classify(t1, t2)
    assert result.result_class == EXPLORATORY
    assert result.reasons == (
        "T2: BY not survived",
        REASON_SIGN,
        REASON_OVERLAP,
        REASON_TEMPORAL,
        "T1: source difference exceeds 0.15",
        "T1: centroid crosswalk difference not available",
        "T1: full-containment crosswalk difference exceeds 0.15",
        "T2: source difference not available",
        "T2: centroid crosswalk difference exceeds 0.15",
    )
    assert REASON_REGIME not in result.reasons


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


def test_qualifier_is_reported_for_an_unsupported_result() -> None:
    t2 = _fold("T2", regime_outcome=_regime(0.5, not_evaluable=True))
    result = _classify(_unsupported("T1", REASON_NOT_EVALUABLE), t2)
    assert result.result_class == UNSUPPORTED
    assert result.qualifiers == (NOT_EVALUABLE_QUALIFIER,)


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

_SOURCE_STATES = (0.0, 0.5, NAN)
_CROSSWALK_STATES = ((0.0, 0.0), (0.0, 0.5), (NAN, 0.0))
_REGIME_STATES = (False, True)

_PRIMARY_BASES: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {
    "replicated": ({}, {}),
    "sign flip": ({"r": 0.1, "lower": -0.1, "upper": 0.3}, {"r": -0.05, "lower": -0.25}),
    "BY in T1 only": ({}, {"by_rejected": False}),
    "no BY": ({"by_rejected": False}, {"by_rejected": False}),
    "unsupported T2": ({}, {"unsupported": True}),
}


def _with_sensitivities(
    fold_id: str, base: dict[str, Any], source: float, crosswalk: Any, down: bool
) -> FoldEvidence:
    fields = dict(base)
    if fields.pop("unsupported", False):
        return _unsupported(fold_id, REASON_TOO_FEW_ELIGIBLE, source_difference=source)
    r = fields.pop("r", 0.5)
    return _fold(
        fold_id,
        r=r,
        source_difference=source,
        crosswalk_differences=crosswalk,
        regime_outcome=_regime(r, downgrade=down),
        **fields,
    )


@pytest.mark.parametrize("base_name", list(_PRIMARY_BASES))
def test_no_sensitivity_can_upgrade_a_class(base_name: str) -> None:
    base_t1, base_t2 = _PRIMARY_BASES[base_name]
    clean = _classify(
        _with_sensitivities("T1", base_t1, 0.0, (0.0, 0.0), False),
        _with_sensitivities("T2", base_t2, 0.0, (0.0, 0.0), False),
    ).result_class
    states = list(itertools.product(_SOURCE_STATES, _CROSSWALK_STATES, _REGIME_STATES))
    for s1, s2 in itertools.product(states, repeat=2):
        result = _classify(
            _with_sensitivities("T1", base_t1, *s1), _with_sensitivities("T2", base_t2, *s2)
        )
        assert result.result_class in config.RESULT_CLASSES
        assert RANK[result.result_class] <= RANK[clean]
        if clean == REPLICATED_DESCRIPTIVE and (s1, s2) != (states[0], states[0]):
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
        ({"source_difference": -0.01}, "source_difference must be a non-negative"),
        ({"source_difference": math.inf}, "source_difference must be a non-negative"),
        ({"crosswalk_differences": (0.0,)}, "need one crosswalk difference"),
        ({"crosswalk_differences": (0.0, 0.0, 0.0)}, "need one crosswalk difference"),
        ({"crosswalk_differences": (0.0, -0.1)}, "full-containment crosswalk difference must"),
        ({"regime_outcome": None}, "needs its R2\\(b\\) regime outcome"),
        ({"regime_outcome": _regime(0.4)}, "regime full_r 0.4 is not the fold estimate 0.5"),
        ({"regime_outcome": RegimeOutcome(NAN, _regime(0.4).checks)}, "is not the fold estimate"),
    ],
)
def test_invalid_fold_evidence(changes: dict[str, Any], match: str) -> None:
    with pytest.raises(ValueError, match=match):
        _fold(**{"fold_id": "T1", **changes})


def test_unsupported_fold_estimates_are_still_range_checked() -> None:
    with pytest.raises(ValueError, match="r must lie in"):
        _unsupported("T1", REASON_NOT_EVALUABLE, r=-1.5)


def test_unsupported_fold_may_carry_a_matching_or_missing_regime() -> None:
    nan_regime = RegimeOutcome(
        NAN,
        tuple(
            PhaseCheck(phase, 9, NAN, not_evaluable_reason=regime.REASON_FULL_R_NOT_FINITE)
            for phase in regime.EXCLUDED_PHASES
        ),
    )
    fold = _unsupported("T1", REASON_NOT_EVALUABLE, regime_outcome=nan_regime)
    assert fold.regime_not_evaluable
    assert _unsupported("T2", REASON_NOT_EVALUABLE).regime is None


def test_regime_round_off_is_tolerated() -> None:
    fold = _fold("T1", regime_outcome=_regime(math.nextafter(0.5, 1.0)))
    assert fold.regime is not None

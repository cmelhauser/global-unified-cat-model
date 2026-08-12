"""Decision 0006 synthetic-only GF4-A control tests."""

from __future__ import annotations

import pytest

from scripts import gf4a_synthetic_rehearsal
from scripts.gf4a_synthetic_rehearsal import (
    GIBIBYTE_BYTES,
    MEMORY_CEILING_BYTES,
    MultiplicityCoordinate,
    SyntheticChunkPlan,
    SyntheticEvent,
    control_digest,
    iter_synthetic_tiles,
    purge_development_periods,
    resume_tile_index,
    run_synthetic_rehearsal,
    split_complete_events,
    validate_control_record,
    validate_multiplicity_family,
)


def test_synthetic_chunk_plan_stays_within_the_declared_ceiling():
    plan = SyntheticChunkPlan(1, 8, 16, 3, 8, 2)

    assert plan.peak_bytes == 6144
    assert MEMORY_CEILING_BYTES == 2 * GIBIBYTE_BYTES
    assert plan.fits_within(MEMORY_CEILING_BYTES)
    assert not plan.fits_within(plan.peak_bytes - 1)


@pytest.mark.parametrize(
    "args",
    [
        (0, 8, 16, 3, 8, 2),
        (1, 0, 16, 3, 8, 2),
        (1, 8, 0, 3, 8, 2),
        (1, 8, 16, 0, 8, 2),
        (1, 8, 16, 3, 0, 2),
        (1, 8, 16, 3, 8, 0),
    ],
)
def test_synthetic_chunk_plan_rejects_non_positive_dimensions(args):
    with pytest.raises(ValueError, match="positive"):
        SyntheticChunkPlan(*args)


def test_synthetic_chunk_plan_rejects_non_positive_ceiling():
    with pytest.raises(ValueError, match="ceiling"):
        SyntheticChunkPlan(1, 1, 1, 1, 1, 1).fits_within(0)


def test_tiles_are_streamed_bounds_without_a_dense_domain():
    tiles = tuple(iter_synthetic_tiles(9, 17, 8, 16))

    assert [(tile.row_start, tile.row_stop, tile.col_start, tile.col_stop) for tile in tiles] == [
        (0, 8, 0, 16),
        (0, 8, 16, 17),
        (8, 9, 0, 16),
        (8, 9, 16, 17),
    ]

    with pytest.raises(ValueError, match="positive"):
        tuple(iter_synthetic_tiles(0, 1, 1, 1))


def test_complete_event_split_and_temporal_purge_are_mechanical():
    events = (SyntheticEvent("synthetic-event-1"), SyntheticEvent("synthetic-event-2"))
    development, held_out = split_complete_events(events, {"synthetic-event-2"})

    assert [event.event_id for event in development] == ["synthetic-event-1"]
    assert [event.event_id for event in held_out] == ["synthetic-event-2"]
    assert purge_development_periods((1, 2, 3, 4), (5,), 1) == (1, 2, 3)

    with pytest.raises(ValueError, match="known subset"):
        split_complete_events(events, {"missing"})
    with pytest.raises(ValueError, match="development"):
        split_complete_events(events, {"synthetic-event-1", "synthetic-event-2"})
    with pytest.raises(ValueError, match="purge"):
        purge_development_periods((1,), (), 0)


def test_multiplicity_and_control_record_reject_unsafe_declarations():
    coordinate = MultiplicityCoordinate(
        "synthetic-region",
        "synthetic-season",
        "synthetic-source",
        "synthetic-fold",
        "synthetic-transform",
        "synthetic-component",
        "synthetic-measure",
    )
    validate_multiplicity_family((coordinate,))

    with pytest.raises(ValueError, match="explicitly synthetic"):
        MultiplicityCoordinate(
            "region",
            "synthetic-season",
            "synthetic-source",
            "synthetic-fold",
            "synthetic-transform",
            "synthetic-component",
            "synthetic-measure",
        )
    with pytest.raises(ValueError, match="unique"):
        validate_multiplicity_family((coordinate, coordinate))
    with pytest.raises(ValueError, match="missing"):
        validate_control_record({})
    with pytest.raises(ValueError, match="prohibit"):
        validate_control_record(
            {
                "rehearsal_id": "synthetic",
                "synthetic_only": False,
                "chunk_plan": "synthetic",
                "event_split": "synthetic",
                "purge_periods": 1,
                "multiplicity_family": "synthetic",
                "no_dense_allocation": True,
                "context_identity": "synthetic-context-identity",
                "variable_semantics": "synthetic-variable-semantics",
                "support": "synthetic-support",
                "conditioning": "synthetic-conditioning",
                "regionalization": "synthetic-regionalization",
                "peril_dependencies": "synthetic-peril-dependencies",
                "lineage": "synthetic-lineage",
                "analysis_estimand": "synthetic-analysis-estimand",
                "validation": "synthetic-validation",
            }
        )


def test_digest_resume_and_fixed_rehearsal_are_reproducible():
    record = {
        "rehearsal_id": "synthetic",
        "synthetic_only": True,
        "chunk_plan": "synthetic",
        "event_split": "synthetic",
        "purge_periods": 1,
        "multiplicity_family": "synthetic",
        "no_dense_allocation": True,
        "context_identity": "synthetic-context-identity",
        "variable_semantics": "synthetic-variable-semantics",
        "support": "synthetic-support",
        "conditioning": "synthetic-conditioning",
        "regionalization": "synthetic-regionalization",
        "peril_dependencies": "synthetic-peril-dependencies",
        "lineage": "synthetic-lineage",
        "analysis_estimand": "synthetic-analysis-estimand",
        "validation": "synthetic-validation",
    }
    assert control_digest(record) == control_digest(dict(reversed(tuple(record.items()))))
    assert resume_tile_index(4, 3) == 3

    with pytest.raises(ValueError, match="leave one"):
        resume_tile_index(1, 1)

    result = run_synthetic_rehearsal()
    assert result.tile_count == 64
    assert result.peak_bytes == 6144
    assert result.kept_periods == tuple(range(1, 11))
    assert result.held_out_events == ("synthetic-event-4",)
    assert result.multiplicity_family_size == 2
    assert result.resume_tile_index == 63
    assert len(result.control_digest) == 64


def test_control_record_rejects_non_synthetic_context_field_groups():
    record = {
        "rehearsal_id": "synthetic",
        "synthetic_only": True,
        "chunk_plan": "synthetic",
        "event_split": "synthetic",
        "purge_periods": 1,
        "multiplicity_family": "synthetic",
        "no_dense_allocation": True,
        "context_identity": "not-synthetic",
        "variable_semantics": "synthetic-variable-semantics",
        "support": "synthetic-support",
        "conditioning": "synthetic-conditioning",
        "regionalization": "synthetic-regionalization",
        "peril_dependencies": "synthetic-peril-dependencies",
        "lineage": "synthetic-lineage",
        "analysis_estimand": "synthetic-analysis-estimand",
        "validation": "synthetic-validation",
    }

    with pytest.raises(ValueError, match="context field groups"):
        validate_control_record(record)


def test_fixed_rehearsal_fails_closed_if_its_budget_is_reduced(monkeypatch):
    monkeypatch.setattr(gf4a_synthetic_rehearsal, "MEMORY_CEILING_BYTES", 1)

    with pytest.raises(RuntimeError, match="exceeds"):
        run_synthetic_rehearsal()

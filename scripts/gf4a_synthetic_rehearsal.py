"""Decision 0006 synthetic-only GF4-A control rehearsal.

This module is deliberately not a pipeline stage.  It uses only small,
in-memory synthetic identifiers and arithmetic to exercise control invariants:
chunk budgeting, tiled iteration, complete-event separation, temporal purge,
multiplicity-family declaration, and interruption/resume bookkeeping.  It
performs no file, network, provider, credential, or primary-data operation.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass

GIBIBYTE_BYTES = 1024**3
MEMORY_CEILING_BYTES = 2 * GIBIBYTE_BYTES
REQUIRED_CONTEXT_FIELD_GROUPS = (
    "context_identity",
    "variable_semantics",
    "support",
    "conditioning",
    "regionalization",
    "peril_dependencies",
    "lineage",
    "analysis_estimand",
    "validation",
)
REQUIRED_CONTROL_FIELDS = (
    "rehearsal_id",
    "synthetic_only",
    "chunk_plan",
    "event_split",
    "purge_periods",
    "multiplicity_family",
    "no_dense_allocation",
    *REQUIRED_CONTEXT_FIELD_GROUPS,
)


@dataclass(frozen=True)
class SyntheticChunkPlan:
    """Small synthetic chunk declaration; it does not allocate a data array."""

    time_steps: int
    rows_per_tile: int
    cols_per_tile: int
    values_per_cell: int
    bytes_per_value: int
    concurrent_buffers: int

    def __post_init__(self) -> None:
        if any(
            value <= 0
            for value in (
                self.time_steps,
                self.rows_per_tile,
                self.cols_per_tile,
                self.values_per_cell,
                self.bytes_per_value,
                self.concurrent_buffers,
            )
        ):
            raise ValueError("synthetic chunk-plan dimensions must be positive")

    @property
    def peak_bytes(self) -> int:
        """Return an upper-bound arithmetic estimate without allocating values."""
        return (
            self.time_steps
            * self.rows_per_tile
            * self.cols_per_tile
            * self.values_per_cell
            * self.bytes_per_value
            * self.concurrent_buffers
        )

    def fits_within(self, ceiling_bytes: int) -> bool:
        """Return whether the declared synthetic plan fits a positive ceiling."""
        if ceiling_bytes <= 0:
            raise ValueError("memory ceiling must be positive")
        return self.peak_bytes <= ceiling_bytes


@dataclass(frozen=True)
class TileBounds:
    """Half-open tile bounds for a synthetic two-dimensional domain."""

    row_start: int
    row_stop: int
    col_start: int
    col_stop: int


@dataclass(frozen=True)
class SyntheticEvent:
    """Opaque synthetic event identifier used only to check split integrity."""

    event_id: str


@dataclass(frozen=True)
class MultiplicityCoordinate:
    """One predeclared synthetic member of the H01-style multiplicity family."""

    region: str
    season: str
    source_path: str
    outer_fold: str
    transform: str
    component: str
    measure: str

    def __post_init__(self) -> None:
        if any(
            not value.startswith("synthetic-")
            for value in (
                self.region,
                self.season,
                self.source_path,
                self.outer_fold,
                self.transform,
                self.component,
                self.measure,
            )
        ):
            raise ValueError("multiplicity coordinates must be explicitly synthetic")


@dataclass(frozen=True)
class SyntheticRehearsalResult:
    """Control-only result; no scientific statistic or data value is reported."""

    control_digest: str
    tile_count: int
    peak_bytes: int
    kept_periods: tuple[int, ...]
    held_out_events: tuple[str, ...]
    multiplicity_family_size: int
    resume_tile_index: int


def iter_synthetic_tiles(
    domain_rows: int,
    domain_cols: int,
    rows_per_tile: int,
    cols_per_tile: int,
) -> Iterator[TileBounds]:
    """Yield synthetic tile bounds without materializing a dense domain."""
    if min(domain_rows, domain_cols, rows_per_tile, cols_per_tile) <= 0:
        raise ValueError("synthetic domain and tile dimensions must be positive")
    for row_start in range(0, domain_rows, rows_per_tile):
        for col_start in range(0, domain_cols, cols_per_tile):
            yield TileBounds(
                row_start=row_start,
                row_stop=min(row_start + rows_per_tile, domain_rows),
                col_start=col_start,
                col_stop=min(col_start + cols_per_tile, domain_cols),
            )


def split_complete_events(
    events: Sequence[SyntheticEvent], held_out_ids: set[str]
) -> tuple[tuple[SyntheticEvent, ...], tuple[SyntheticEvent, ...]]:
    """Keep each synthetic event wholly in development or holdout."""
    known_ids = {event.event_id for event in events}
    if not events or not held_out_ids or not held_out_ids <= known_ids:
        raise ValueError("held-out synthetic events must be a non-empty known subset")
    development = tuple(event for event in events if event.event_id not in held_out_ids)
    held_out = tuple(event for event in events if event.event_id in held_out_ids)
    if not development:
        raise ValueError("a synthetic development event is required")
    return development, held_out


def purge_development_periods(
    development_periods: Sequence[int], held_out_periods: Sequence[int], purge_periods: int
) -> tuple[int, ...]:
    """Remove synthetic development periods within the declared purge distance."""
    if purge_periods < 0 or not held_out_periods:
        raise ValueError("purge must be non-negative and holdout periods non-empty")
    return tuple(
        period
        for period in development_periods
        if all(abs(period - held_out) > purge_periods for held_out in held_out_periods)
    )


def validate_multiplicity_family(family: Sequence[MultiplicityCoordinate]) -> None:
    """Require a non-empty, duplicate-free synthetic multiplicity declaration."""
    if not family or len(set(family)) != len(family):
        raise ValueError("synthetic multiplicity family must be non-empty and unique")


def validate_control_record(record: Mapping[str, object]) -> None:
    """Reject missing or non-synthetic rehearsal declarations before a run."""
    missing = [
        field
        for field in REQUIRED_CONTROL_FIELDS
        if field not in record or record[field] is None or record[field] == ""
    ]
    if missing:
        raise ValueError(f"synthetic control record is missing: {', '.join(missing)}")
    if record["synthetic_only"] is not True or record["no_dense_allocation"] is not True:
        raise ValueError("control record must explicitly prohibit non-synthetic or dense work")
    for field in REQUIRED_CONTEXT_FIELD_GROUPS:
        value = record[field]
        if not isinstance(value, str) or not value.startswith("synthetic-"):
            raise ValueError("context field groups must be explicitly synthetic")


def control_digest(record: Mapping[str, object]) -> str:
    """Return a deterministic digest of declarations, not a data-derived checksum."""
    payload = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def resume_tile_index(total_tiles: int, completed_tiles: int) -> int:
    """Rehearse resumable control flow without creating a checkpoint artifact."""
    if total_tiles <= 0 or completed_tiles < 0 or completed_tiles >= total_tiles:
        raise ValueError("completed synthetic tiles must leave one tile to resume")
    return completed_tiles


def run_synthetic_rehearsal() -> SyntheticRehearsalResult:
    """Run the fixed, non-scientific Decision 0006 control rehearsal."""
    plan = SyntheticChunkPlan(
        time_steps=1,
        rows_per_tile=8,
        cols_per_tile=16,
        values_per_cell=3,
        bytes_per_value=8,
        concurrent_buffers=2,
    )
    if not plan.fits_within(MEMORY_CEILING_BYTES):
        raise RuntimeError("synthetic chunk plan exceeds the approved memory ceiling")

    tiles = iter_synthetic_tiles(64, 128, plan.rows_per_tile, plan.cols_per_tile)
    tile_count = sum(1 for _ in tiles)

    events = tuple(SyntheticEvent(f"synthetic-event-{index}") for index in range(1, 5))
    _, held_out = split_complete_events(events, {"synthetic-event-4"})
    kept_periods = purge_development_periods(tuple(range(1, 13)), (13, 14), purge_periods=2)

    family = (
        MultiplicityCoordinate(
            "synthetic-region-a",
            "synthetic-season-a",
            "synthetic-source-a",
            "synthetic-fold-a",
            "synthetic-transform-a",
            "synthetic-component-a",
            "synthetic-measure-a",
        ),
        MultiplicityCoordinate(
            "synthetic-region-b",
            "synthetic-season-b",
            "synthetic-source-b",
            "synthetic-fold-b",
            "synthetic-transform-b",
            "synthetic-component-b",
            "synthetic-measure-b",
        ),
    )
    validate_multiplicity_family(family)

    record = {
        "rehearsal_id": "gf4a-synthetic-control-v1",
        "synthetic_only": True,
        "chunk_plan": "one-time-step/tiled/no-array-allocation",
        "event_split": "complete-synthetic-event-holdout",
        "purge_periods": 2,
        "multiplicity_family": "two-synthetic-coordinates",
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
    validate_control_record(record)
    return SyntheticRehearsalResult(
        control_digest=control_digest(record),
        tile_count=tile_count,
        peak_bytes=plan.peak_bytes,
        kept_periods=kept_periods,
        held_out_events=tuple(event.event_id for event in held_out),
        multiplicity_family_size=len(family),
        resume_tile_index=resume_tile_index(tile_count, tile_count - 1),
    )

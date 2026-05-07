"""Pipeline orchestrator for GUCM-H (Phase 2).

This runner executes the 15-stage peril pipelines defined under ``perils/<peril_key>/``,
using the peril registry in :mod:`gucm.perils.registry` as the single source of truth
for which perils exist.

Key contracts enforced here (see ``docs/implementation_plan.md``):

- Orchestration is registry-driven (no hard-coded peril list).
- Stage 13 always consumes a shared per-year :class:`~gucm.climate_state.state.ClimateState`
  stream; the same stream id is written to the run manifest and stage-13 manifests.
- All stages emit a stage manifest; the run emits a top-level run manifest.
- ``--dry-run`` skips downloads and heavy numerics in future implementations; today it
  still writes manifests and the same Phase 2 synthetic ClimateState stream as a normal
  run (see :data:`CLIMATE_STATE_MODE_PHASE2`).

Contract note: :data:`CLIMATE_STATE_MODE_PHASE2` is ``"synthetic"`` for every Phase 2
invocation so stream ids and manifests stay self-consistent. When historical or
scenario-conditioned sampling lands, the mode passed to the sampler and to
:func:`gucm.climate_state.sampler.climate_state_stream_id` must match the manifest—never
label a run ``"historical"`` while still drawing :func:`gucm.climate_state.sampler.sample_synthetic`.
"""

from __future__ import annotations

import argparse
import importlib
import json
import sys
from collections.abc import Sequence
from dataclasses import replace
from typing import Any

from gucm._config import RNG_SEED
from gucm._determinism import derive_seed
from gucm._io import ensure_dir
from gucm._runs import run_manifest_path, run_root, stage_root
from gucm.climate_state.sampler import climate_state_stream_id, sample_synthetic, to_manifest_year_entries
from gucm.climate_state.state import ClimateState
from gucm.perils.registry import PERILS
from gucm.perils.registry import peril_keys as registry_peril_keys
from gucm.stage_args import StageArgs

RUN_MANIFEST_SCHEMA_VERSION = "1.0"

# Phase 2: single mode for both dry-run and full skeleton runs; bumps when semantics change.
CLIMATE_STATE_MODE_PHASE2 = "synthetic"

STAGE_ORDER: tuple[str, ...] = (
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "11b",
    "12",
    "13",
    "14",
    "15",
)

_STAGES_SET = frozenset(STAGE_ORDER)


def build_parser() -> argparse.ArgumentParser:
    """Construct the CLI parser (no side effects)."""

    return argparse.ArgumentParser(
        prog="run_pipeline.py",
        description=(
            "Run GUCM-H peril pipelines. Perils and stable ids come from "
            "gucm.perils.registry; this script only orchestrates imports and manifests."
        ),
    )


def _register_arguments(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--peril",
        required=True,
        metavar="KEY",
        help="Peril registry key or the literal 'all' to run every registered peril.",
    )
    p.add_argument("--run-id", default="dev", metavar="ID", help="Logical run identifier (output path anchor).")
    p.add_argument("--only", default=None, metavar="STAGE", help="Run a single stage (e.g. 01, 13, or 11b).")
    p.add_argument("--from", dest="from_stage", default=None, metavar="STAGE", help="Start at this stage (inclusive).")
    p.add_argument(
        "--skip",
        default=None,
        metavar="LIST",
        help="Comma-separated stages to omit (e.g. 14,15 or 11b).",
    )
    p.add_argument("--skip-ml", action="store_true", help="Layer-4 stages may record a skip in the manifest.")
    p.add_argument(
        "--n-years",
        type=int,
        default=1000,
        metavar="N",
        help="Catalog length (simulation years); must be >= 1.",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Future: skip heavy IO/numerics. Phase 2 still writes manifests and synthetic climate draws.",
    )
    p.add_argument(
        "--validate",
        action="store_true",
        help="Reserved: enable validation-data emphasis in stages that support it.",
    )


def _normalize_stage_token(raw: str) -> str:
    token = raw.strip()
    if not token:
        raise ValueError("stage token must be non-empty")
    if token == "11b":
        return "11b"
    return token.zfill(2)


def _parse_stage_set(spec: str | None) -> set[str]:
    if not spec:
        return set()
    out: set[str] = set()
    for raw in (s.strip() for s in spec.split(",")):
        if not raw:
            continue
        out.add(_normalize_stage_token(raw))
    return out


def _stage_sequence(only: str | None, from_stage: str | None, skip: set[str]) -> list[str]:
    stages = list(STAGE_ORDER)
    if only is not None:
        one = _normalize_stage_token(only)
        return [one] if one not in skip else []
    if from_stage is not None:
        start = _normalize_stage_token(from_stage)
        idx0 = STAGE_ORDER.index(start)
        stages = [s for s in stages if STAGE_ORDER.index(s) >= idx0]
    return [s for s in stages if s not in skip]


def _validate_cli(ns: argparse.Namespace) -> None:
    if ns.n_years < 1:
        raise ValueError("--n-years must be >= 1")

    allowed = set(registry_peril_keys())
    if ns.peril != "all" and ns.peril not in allowed:
        raise ValueError(f"unknown peril {ns.peril!r}; expected one of {sorted(allowed)!r} or 'all'")

    if ns.only is not None:
        tok = _normalize_stage_token(ns.only)
        if tok not in _STAGES_SET:
            raise ValueError(f"unknown stage in --only: {ns.only!r}; valid tokens: {list(STAGE_ORDER)!r}")

    if ns.from_stage is not None:
        tok = _normalize_stage_token(ns.from_stage)
        if tok not in _STAGES_SET:
            raise ValueError(f"unknown stage in --from: {ns.from_stage!r}; valid tokens: {list(STAGE_ORDER)!r}")

    for s in _parse_stage_set(ns.skip):
        if s not in _STAGES_SET:
            raise ValueError(f"unknown stage in --skip: {s!r}; valid tokens: {list(STAGE_ORDER)!r}")


def _load_stage_module(peril_key: str, stage: str) -> Any:
    """Import ``perils.<peril_key>.<module>`` using the package ``STAGES`` map."""

    pkg = f"perils.{peril_key}"
    try:
        peril_pkg = importlib.import_module(pkg)
        stage_mod_name = peril_pkg.STAGES[stage]
    except ModuleNotFoundError as e:
        raise ModuleNotFoundError(f"Peril package missing or not importable: {pkg!r}") from e
    except KeyError as e:
        raise KeyError(f"No stage {stage!r} registered under {pkg} (check {pkg}.STAGES).") from e
    return importlib.import_module(f"{pkg}.{stage_mod_name}")


def write_run_manifest(
    run_id: str,
    perils_run: Sequence[str],
    stages_run: Sequence[str],
    dry_run: bool,
    n_years: int,
    climate_mode: str,
    climate_stream_id: str,
) -> None:
    """Write a versioned top-level run manifest under ``runs/<run_id>/manifest.json``."""

    path = run_manifest_path(run_id)
    ensure_dir(path.parent)
    payload = {
        "schema_version": RUN_MANIFEST_SCHEMA_VERSION,
        "run_id": run_id,
        "dry_run": dry_run,
        "n_years": n_years,
        "rng_seed_base": RNG_SEED,
        "perils": list(perils_run),
        "stages": list(stages_run),
        "climate_state": {"mode": climate_mode, "stream_id": climate_stream_id},
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_one_peril(
    ns: argparse.Namespace,
    peril_key: str,
    stages: Sequence[str],
    climate_states: list[ClimateState],
    climate_stream_id: str,
) -> None:
    """Run the requested stage sequence for one peril."""

    spec = next(p for p in PERILS if p.peril_key == peril_key)
    for stage in stages:
        module = _load_stage_module(peril_key, stage)
        stage_name = module.STAGE_NAME
        stage_dir = stage_root(ns.run_id, peril_key, stage, stage_name)
        ensure_dir(stage_dir)

        seed = derive_seed(RNG_SEED, ns.run_id, peril_key, stage, None)

        stage_args = StageArgs(
            run_id=ns.run_id,
            peril_key=peril_key,
            stage=stage,
            stage_name=stage_name,
            n_years=ns.n_years,
            dry_run=ns.dry_run,
            validate=ns.validate,
            skip_ml=ns.skip_ml,
            seed=seed,
            stage_dir=str(stage_dir),
        )

        if stage == "13":
            stage_args = replace(
                stage_args,
                climate_state_stream_id=climate_stream_id,
                climate_state_year_entries=to_manifest_year_entries(
                    climate_states,
                    fields_used=list(spec.climate_frequency_fields or ("ENSO34",)),
                ),
            )

        module.main(stage_args)


def main(argv: list[str] | None = None) -> int:
    """Parse CLI, validate, orchestrate stages, return process exit code."""

    p = build_parser()
    _register_arguments(p)
    ns = p.parse_args(argv)

    try:
        _validate_cli(ns)
    except ValueError as exc:
        print(f"run_pipeline.py: {exc}", file=sys.stderr)
        return 2

    skip = _parse_stage_set(ns.skip)
    stages = _stage_sequence(ns.only, ns.from_stage, skip)

    if ns.peril == "all":
        perils = registry_peril_keys()
    else:
        perils = [ns.peril]

    climate_states = sample_synthetic(CLIMATE_STATE_MODE_PHASE2, ns.run_id, ns.n_years)
    stream_id = climate_state_stream_id(CLIMATE_STATE_MODE_PHASE2, ns.run_id, ns.n_years)

    ensure_dir(run_root(ns.run_id))
    write_run_manifest(
        run_id=ns.run_id,
        perils_run=perils,
        stages_run=stages,
        dry_run=ns.dry_run,
        n_years=ns.n_years,
        climate_mode=CLIMATE_STATE_MODE_PHASE2,
        climate_stream_id=stream_id,
    )

    for peril_key in perils:
        run_one_peril(ns, peril_key, stages, climate_states, stream_id)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

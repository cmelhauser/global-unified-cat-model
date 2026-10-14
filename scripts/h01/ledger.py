"""H01 frozen static-support ledger file (manifest section 3 rule 7; R5 Stage B; R6).

Membership rule 7: "The static water sets, components, and weights are computed
once per path and frozen with the ledger digest." R5 Stage B hashes the two
reanalysis static-field assets, computes and freezes their static water sets,
components, and weights with the vertex table, and assigns the ledger version
and digest; the ledger identity row makes "any geometry, mask, operator, or
weight change ... a new version requiring review". This module is the
machine-readable part of that ledger: one canonical JSON file, written once,
whose SHA-256 is the ledger digest.

For each frozen path (:data:`FROZEN_PATHS` at Stage B, :data:`ALL_PATHS` at the Stage C gate) the file records the
static-field record it was computed from, the digest of the path's grid, water
set, and every basin weight set with its rule 3 dropped components
(:func:`support_sha256`), the dropped-component list per basin, and the support
records. It also records the ledger identity, the configuration digest, and
the vertex table with its digest.

The OISST water set needs every study day, which Stage C delivers, so Stage B
freezes the two reanalysis paths only (ledger 1.0.0) and the Stage C gate freezes
all three paths in a new version (owner decision O1, 2026-10-11): the OISST
entry's source is one digest of every final daily file's record and SHA-256
(:func:`oisst_source`).

Stage D (``scripts.h01.runner``) reads the file at operator step 1 ("verify ...
the ledger's source-support and geometry versions"): it stops unless the file
names the bound version, freezes all three paths
(:meth:`FrozenLedger.require_all_paths`), names the current configuration digest
and vertex table, and names the plan's static-field records and OISST files
(:func:`parse_ledger`, :meth:`FrozenLedger.check_sources`,
:meth:`FrozenLedger.check_oisst_source`). After step 2 it stops unless each
path's recomputed static support has the frozen digest
(:meth:`FrozenLedger.check_support`): the reanalysis paths before any OISST day
is read, the OISST path after its pass 1.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import asdict, dataclass
from datetime import date
from itertools import pairwise
from typing import Any

import numpy as np
from numpy.typing import ArrayLike

from scripts.h01 import config, pipeline, records
from scripts.h01.geometry import BASELINE_AREA_MODEL
from scripts.h01.records import AssetRecord

LEDGER_FORMAT = "H01-LEDGER-STATIC-SUPPORT-v1"
LEDGER_ID = "H01-BASIN-MASK-LEDGER"
# R5 Stage B: the paths whose static fields exist before the Stage C data.
FROZEN_PATHS: tuple[str, ...] = (config.PATH_ERA5, config.PATH_MERRA2)
# The Stage C gate (O1) adds the OISST path, whose water set needs every study day.
ALL_PATHS: tuple[str, ...] = pipeline.PATHS

_SHA256_HEX = re.compile(r"[0-9a-f]{64}")


def vertex_table() -> dict[str, object]:
    """The frozen basin and exclusion polygons (the geometry reference row), as plain data."""
    return {
        "basins": [asdict(basin) for basin in config.BASINS],
        "exclusions": [asdict(exclusion) for exclusion in config.EXCLUSIONS],
    }


def vertex_table_sha256() -> str:
    """SHA-256 of the canonical JSON of :func:`vertex_table`."""
    return records.payload_sha256(vertex_table())


def _json(value: object) -> object:
    """``value`` as it reads back from canonical JSON (tuples become lists)."""
    return json.loads(records.canonical_payload({"value": value}))["value"]


def _add_array(digest: Any, array: ArrayLike) -> None:
    values = np.ascontiguousarray(array)
    digest.update(f"{values.dtype.str}{values.shape}\n".encode("ascii"))
    digest.update(values.tobytes())


def support_sha256(part: pipeline.PathStatic) -> str:
    """SHA-256 of one path's static support: grid, water set, and weights (rules 1--5).

    Each basin weight set adds its key (basin, crosswalk variant, area model),
    its rule 3 dropped components, and its sparse rows, columns, and weights.
    Every array adds its dtype and shape first, so no two supports share a
    digest by concatenation.
    """
    digest = hashlib.sha256(records.canonical_payload({"path": part.path}) + b"\n")
    arrays: tuple[ArrayLike, ...] = (part.grid.lats, part.grid.lons, part.water)
    for array in arrays:
        _add_array(digest, array)
    for key in sorted(part.weights):
        basin = part.weights[key]
        label = {"key": key, "dropped": [asdict(c) for c in basin.dropped_components]}
        digest.update(records.canonical_payload(label) + b"\n")
        arrays = (basin.rows, basin.cols, basin.weights_m2)
        for array in arrays:
            _add_array(digest, array)
    return digest.hexdigest()


def support_digests(static: pipeline.StaticSupport) -> dict[str, str]:
    """:func:`support_sha256` of every path, keyed by path (the Stage D run record)."""
    return {path: support_sha256(static.path(path)) for path in pipeline.PATHS}


def _asset_source(source: AssetRecord) -> dict[str, object]:
    return {
        "record_id": source.record_id,
        "doi": source.doi,
        "filename": source.filename,
        "asset_sha256": source.asset_sha256,
    }


def oisst_source(days: Sequence[tuple[date, AssetRecord]]) -> dict[str, object]:
    """The ledger's source entry for the OISST path: every final daily file, in one digest.

    The digest covers each day, its record ID, and its file's SHA-256, in day
    order, so any other, missing, added, or changed OISST file is a different
    source (a new ledger version requiring review).
    """
    if not days:
        raise ValueError("the OISST source names no day")
    if any(later <= earlier for (earlier, _), (later, _) in pairwise(days)):
        raise ValueError("the OISST source days must be strictly increasing")
    listed = [[day.isoformat(), rec.record_id, rec.asset_sha256] for day, rec in days]
    first, last = listed[0][0], listed[-1][0]
    return {
        "record_id": f"oisst-days:{first}..{last}:{len(listed)}",
        "doi": config.DOI_OISST,
        "filename": f"{len(listed)} final daily files",
        "asset_sha256": records.payload_sha256({"days": listed}),
    }


def _path_entry(part: pipeline.PathStatic, source: Mapping[str, object]) -> dict[str, object]:
    baseline = (config.BASELINE_CROSSWALK, BASELINE_AREA_MODEL)
    return {
        "source": dict(source),
        "grid_shape": part.grid.shape,
        "n_water_cells": int(part.water.sum()),
        "static_support_sha256": support_sha256(part),
        "dropped_components": {
            basin_id: [asdict(c) for c in part.weights[(basin_id, *baseline)].dropped_components]
            for basin_id in config.REPORTING_BASIN_IDS
        },
        "support": [pipeline.plain_record(rec) for rec in part.records],
    }


def check_identity(ledger_version: str, ledger_date: str) -> None:
    """The ledger identity row: a non-empty version and a ``YYYY-MM-DD`` date."""
    if not isinstance(ledger_version, str) or not ledger_version.strip():
        raise ValueError(f"ledger_version must be a non-empty string: {ledger_version!r}")
    try:
        dated = date.fromisoformat(ledger_date).isoformat() == ledger_date
    except (TypeError, ValueError):
        dated = False
    if not dated:
        raise ValueError(f"ledger_date must be a YYYY-MM-DD date: {ledger_date!r}")


def ledger_document(
    ledger_version: str,
    ledger_date: str,
    parts: Iterable[pipeline.PathStatic],
    sources: Mapping[str, AssetRecord],
    oisst_days: Sequence[tuple[date, AssetRecord]] | None = None,
) -> dict[str, object]:
    """The ledger of the frozen paths (R5 Stage B; rules 3 and 7; O1 at the Stage C gate).

    ``parts`` holds the static support of each of :data:`FROZEN_PATHS`, and
    ``sources`` the static-field record each was computed from, by path. With
    ``oisst_days`` (every study day and its verified file record, in day
    order) it also freezes the OISST path, so ``parts`` then holds all of
    :data:`ALL_PATHS`.
    """
    check_identity(ledger_version, ledger_date)
    by_path = {part.path: part for part in parts}
    frozen = FROZEN_PATHS if oisst_days is None else ALL_PATHS
    for name, paths, expected in (
        ("static supports", by_path, frozen),
        ("static-field records", sources, FROZEN_PATHS),
    ):
        if sorted(paths) != sorted(expected):
            raise ValueError(f"a ledger freezes {list(expected)}; got {name} of {list(paths)}")
    entries = {
        path: _path_entry(by_path[path], _asset_source(sources[path])) for path in FROZEN_PATHS
    }
    if oisst_days is not None:
        entries = {
            config.PATH_OISST: _path_entry(by_path[config.PATH_OISST], oisst_source(oisst_days)),
            **entries,
        }
    return {
        "format": LEDGER_FORMAT,
        "ledger_id": LEDGER_ID,
        "ledger_version": ledger_version,
        "ledger_date": ledger_date,
        "config_version": config.CONFIG_VERSION,
        "configuration_digest": config.configuration_digest(),
        "vertex_table": vertex_table(),
        "vertex_table_sha256": vertex_table_sha256(),
        "paths": entries,
    }


def ledger_bytes(document: Mapping[str, object]) -> bytes:
    """The ledger file: canonical JSON of ``document`` and a final newline."""
    return records.canonical_payload(document) + b"\n"


@dataclass(frozen=True)
class FrozenLedger:
    """What Stage D checks a run against: the version and, per frozen path, its freeze.

    ``sources`` maps each frozen path to the ``(record_id, asset_sha256)`` of
    its static-field record (for OISST, of its daily files, :func:`oisst_source`);
    ``support_sha256`` to its static-support digest.
    """

    ledger_version: str
    sources: Mapping[str, tuple[str, str]]
    support_sha256: Mapping[str, str]

    def check_sources(self, sources: Mapping[str, AssetRecord]) -> None:
        """Operator step 1: each frozen path's static-field record is the frozen one."""
        for path in FROZEN_PATHS:
            rec = sources[path]
            record_id, sha256 = self.sources[path]
            if (rec.record_id, rec.asset_sha256) != (record_id, sha256):
                raise ValueError(
                    f"ledger {self.ledger_version!r} froze the {path} static support from "
                    f"record {record_id!r} (SHA-256 {sha256}), not {rec.record_id!r} "
                    f"(SHA-256 {rec.asset_sha256}); another static field is a new ledger "
                    "version requiring review"
                )

    def require_all_paths(self) -> None:
        """Stage D needs the OISST support too, which only the Stage C gate freezes (O1)."""
        if sorted(self.support_sha256) != sorted(ALL_PATHS):
            raise ValueError(
                f"ledger {self.ledger_version!r} freezes {sorted(self.support_sha256)}, not "
                f"{sorted(ALL_PATHS)}: the OISST support is frozen at the Stage C gate"
            )

    def check_oisst_source(self, days: Sequence[tuple[date, AssetRecord]]) -> None:
        """Operator step 1: the plan's OISST files are the frozen ones."""
        record_id, sha256 = self.sources[config.PATH_OISST]
        source = oisst_source(days)
        if (source["record_id"], source["asset_sha256"]) != (record_id, sha256):
            raise ValueError(
                f"ledger {self.ledger_version!r} froze the OISST support from {record_id!r} "
                f"(SHA-256 {sha256}), not {source['record_id']!r} (SHA-256 "
                f"{source['asset_sha256']}); other OISST files are a new ledger version "
                "requiring review"
            )

    def check_support(self, parts: Mapping[str, pipeline.PathStatic]) -> None:
        """After step 2: each given path's recomputed static support is the frozen one.

        Rule 7: the water sets, components, and weights are frozen with the
        ledger digest, so any difference is a stop before a basin-month is read.
        """
        for path, part in parts.items():
            if path not in self.support_sha256:
                raise ValueError(f"ledger {self.ledger_version!r} froze no {path} static support")
            digest = support_sha256(part)
            if digest != self.support_sha256[path]:
                raise ValueError(
                    f"the {path} static support has SHA-256 {digest}, not the "
                    f"{self.support_sha256[path]} that ledger {self.ledger_version!r} froze; "
                    "a water set, component, or weight change is a new ledger version "
                    "requiring review"
                )


def _reject_constant(name: str) -> object:
    raise ValueError(f"non-finite JSON constant {name}")


def _text(document: Mapping[str, Any], *keys: str) -> str:
    """The non-empty string at ``document[keys[0]][keys[1]]...``, or raise."""
    value: Any = document
    for key in keys:
        value = value.get(key) if isinstance(value, dict) else None
    if not isinstance(value, str) or not value:
        raise ValueError(f"the ledger's {'.'.join(keys)} is not a non-empty string")
    return value


def _sha256(document: Mapping[str, Any], *keys: str) -> str:
    value = _text(document, *keys)
    if not _SHA256_HEX.fullmatch(value):
        raise ValueError(f"the ledger's {'.'.join(keys)} is not a SHA-256 hex digest")
    return value


def parse_ledger(data: bytes) -> FrozenLedger:
    """Read a ledger file's bytes; raise unless it is a canonical ledger of this configuration.

    The ledger must be in canonical form, of :data:`LEDGER_FORMAT`, frozen
    under the current configuration digest and vertex table, and freeze
    exactly :data:`FROZEN_PATHS` (Stage B) or :data:`ALL_PATHS` (the Stage C
    gate). The caller checks the bytes against the bound ledger digest and the
    version against the bound version.
    """
    try:
        parsed = json.loads(data.decode("utf-8"), parse_constant=_reject_constant)
    except ValueError as exc:  # also a UnicodeDecodeError
        raise ValueError(f"the ledger is not JSON: {exc}") from exc
    if not isinstance(parsed, dict) or ledger_bytes(parsed) != data:
        raise ValueError("the ledger is not a JSON object in canonical form")
    expected = {
        "format": LEDGER_FORMAT,
        "ledger_id": LEDGER_ID,
        "config_version": config.CONFIG_VERSION,
        "configuration_digest": config.configuration_digest(),
        "vertex_table": _json(vertex_table()),
        "vertex_table_sha256": vertex_table_sha256(),
    }
    for key, value in expected.items():
        if parsed.get(key) != value:
            raise ValueError(
                f"the ledger's {key} is not this configuration's: a geometry or "
                "configuration change is a new ledger version requiring review"
            )
    version = _text(parsed, "ledger_version")
    frozen = parsed.get("paths")
    if not isinstance(frozen, dict) or sorted(frozen) not in (
        sorted(FROZEN_PATHS),
        sorted(ALL_PATHS),
    ):
        raise ValueError(
            f"the ledger must freeze exactly {list(FROZEN_PATHS)} or {list(ALL_PATHS)}"
        )
    sources = {
        path: (
            _text(frozen, path, "source", "record_id"),
            _sha256(frozen, path, "source", "asset_sha256"),
        )
        for path in frozen
    }
    digests = {path: _sha256(frozen, path, "static_support_sha256") for path in frozen}
    return FrozenLedger(version, sources, digests)

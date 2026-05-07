"""Provenance manifest schema.

Every pipeline stage must emit a manifest that records:
- what ran (stage/peril/run identifiers),
- what inputs were used (paths + checksums),
- what outputs were produced (paths + checksums),
- what assumptions and quality flags were active.

In early phases, the manifest is a lightweight dataclass; later phases can extend
fields without breaking readers (minor-version additions).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from gucm._time import utc_now_iso


@dataclass(frozen=True)
class Manifest:
    """Stage-level provenance manifest."""

    stage: str
    peril_key: str
    run_id: str
    created_utc: str = field(default_factory=utc_now_iso)
    inputs: dict[str, Any] = field(default_factory=dict)
    outputs: dict[str, Any] = field(default_factory=dict)
    assumptions: dict[str, Any] = field(default_factory=dict)
    quality_flags: dict[str, Any] = field(default_factory=dict)
    schema_versions: dict[str, str] = field(default_factory=dict)


def to_dict(manifest: Manifest) -> dict[str, Any]:
    """Convert a manifest to a JSON/YAML-serializable dict."""

    return asdict(manifest)

"""Repository I/O helpers for small, governed artifacts.

This module is intentionally narrow: it only covers helper I/O used throughout the
pipeline substrate (manifests, small JSON/YAML files, directory creation).

Large scientific datasets (ERA5 fields, hazard rasters, etc.) are handled by
per-stage code and are written outside git (typically under ``runs/``).
"""

from __future__ import annotations

import json
import pathlib
from typing import Any

import yaml

from gucm._manifest import Manifest, to_dict


def ensure_dir(path: str | pathlib.Path) -> pathlib.Path:
    """Create a directory if it does not exist and return it as a ``Path``."""

    p = pathlib.Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def write_manifest(path: str | pathlib.Path, manifest: Manifest) -> None:
    """Write a :class:`gucm._manifest.Manifest` to JSON or YAML based on suffix."""

    p = pathlib.Path(path)
    ensure_dir(p.parent)
    data = to_dict(manifest)
    if p.suffix.lower() in {".yml", ".yaml"}:
        p.write_text(yaml.safe_dump(data, sort_keys=True), encoding="utf-8")
    else:
        p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_json(path: str | pathlib.Path) -> dict[str, Any]:
    """Read a JSON object from disk and return it as a dict.

    Raises:
        TypeError: if the top-level JSON value is not an object/dict.
    """

    p = pathlib.Path(path)
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise TypeError("Expected JSON object at top level")
    return data

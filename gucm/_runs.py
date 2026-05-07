"""Run directory conventions.

The implementation plan requires a stable artifact layout under ``runs/<run_id>/`` so
stages never invent ad-hoc paths and manifests are discoverable.
"""

from __future__ import annotations

import pathlib


def run_root(run_id: str) -> pathlib.Path:
    """Return the root directory for a run."""

    return pathlib.Path("runs") / run_id


def stage_root(run_id: str, peril_key: str, stage: str, stage_name: str) -> pathlib.Path:
    """Return a peril stage directory like ``runs/<run_id>/<peril_key>/<NN>_<name>/``."""

    return run_root(run_id) / peril_key / f"{stage}_{stage_name}"


def run_manifest_path(run_id: str) -> pathlib.Path:
    """Return the path to the top-level run manifest."""

    return run_root(run_id) / "manifest.json"

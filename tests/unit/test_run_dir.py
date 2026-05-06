from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from gucm.config import ELT_FILENAME, EP_FILENAME, METADATA_FILENAME
from gucm.outputs.run_dir import impact_result_from_run_dir, validate_baseline_run_directory


def _write_run(tmp: Path, *, aal: float = 10.0) -> None:
    elt = pd.DataFrame(
        {
            "event_id": [1, 2],
            "event_name": ["a", "b"],
            "year": [2000, 2001],
            "loss": [1.0, 2.0],
            "loss_ratio": [0.01, 0.02],
        }
    )
    ep_oep = pd.DataFrame({"return_period_yr": [2.0, 10.0, 100.0], "loss": [12.0, 25.0, 80.0]})
    ep_aep = pd.DataFrame({"return_period_yr": [2.0, 10.0], "loss": [8.0, 18.0]})
    ep = pd.concat(
        [
            ep_oep.assign(curve_type="OEP"),
            ep_aep.assign(curve_type="AEP"),
        ],
        ignore_index=True,
    )
    meta = {"run_id": "t", "aal": aal}
    elt.to_parquet(tmp / ELT_FILENAME, index=False)
    ep.to_parquet(tmp / EP_FILENAME, index=False)
    with (tmp / METADATA_FILENAME).open("w", encoding="utf-8") as f:
        json.dump(meta, f)


def test_impact_result_from_run_dir_roundtrip(tmp_path: Path) -> None:
    _write_run(tmp_path)
    r = impact_result_from_run_dir(tmp_path)
    assert len(r.elt) == 2
    assert r.aal == 10.0
    assert r.ep_oep["return_period_yr"].iloc[0] == 2.0


def test_validate_baseline_run_directory_passes(tmp_path: Path) -> None:
    _write_run(tmp_path)
    ok, report = validate_baseline_run_directory(tmp_path)
    assert ok is True
    assert report.passed is True

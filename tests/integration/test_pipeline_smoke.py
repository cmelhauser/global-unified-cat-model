from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

import gucm.hazard.tc  # noqa: F401
from gucm.config import ELT_FILENAME, EP_FILENAME, METADATA_FILENAME
from gucm.hazard.registry import list_perils
from gucm.outputs.run_dir import impact_result_from_run_dir, validate_baseline_run_directory
from gucm.pipeline_baseline import TcBaselinePipelineConfig, run_tc_baseline_pipeline


def test_registry_lists_tc() -> None:
    assert "TC" in list_perils()


def test_validate_run_dir_smoke(tmp_path: Path) -> None:
    elt = pd.DataFrame(
        {
            "event_id": [1, 2, 3],
            "event_name": ["a", "b", "c"],
            "year": [2000, 2001, 2002],
            "loss": [1.0, 2.0, 3.0],
            "loss_ratio": [0.01, 0.02, 0.03],
        }
    )
    ep_oep = pd.DataFrame({"return_period_yr": [2.0, 10.0, 100.0], "loss": [12.0, 25.0, 80.0]})
    ep_aep = pd.DataFrame({"return_period_yr": [2.0, 10.0, 100.0], "loss": [8.0, 18.0, 60.0]})
    ep = pd.concat(
        [ep_oep.assign(curve_type="OEP"), ep_aep.assign(curve_type="AEP")],
        ignore_index=True,
    )
    meta = {"run_id": "smoke", "aal": 10.0}
    elt.to_parquet(tmp_path / ELT_FILENAME, index=False)
    ep.to_parquet(tmp_path / EP_FILENAME, index=False)
    with (tmp_path / METADATA_FILENAME).open("w", encoding="utf-8") as f:
        json.dump(meta, f)

    r = impact_result_from_run_dir(tmp_path)
    ok, _rep = validate_baseline_run_directory(tmp_path)
    assert ok is True
    assert r.aal == 10.0


def test_pipeline_unknown_peril_raises(tmp_path: Path) -> None:
    raw = tmp_path / "in.csv"
    raw.write_text("latitude,longitude,value,impf_TC\n1,2,100,1\n")
    cfg = TcBaselinePipelineConfig(
        raw_exposure=raw,
        processed_exposure=tmp_path / "out.parquet",
        hazard_hdf5=tmp_path / "h.h5",
        peril="NOT_A_PERIL",
    )
    with pytest.raises(ValueError, match="Unknown peril"):
        run_tc_baseline_pipeline(cfg)


def test_pipeline_unknown_registered_only_tc(tmp_path: Path) -> None:
    """``FL`` is not registered; pipeline should fail before any CLIMADA hazard work."""
    raw = tmp_path / "in.csv"
    raw.write_text("latitude,longitude,value,impf_TC\n1,2,100,1\n")
    cfg = TcBaselinePipelineConfig(
        raw_exposure=raw,
        processed_exposure=tmp_path / "out2.parquet",
        hazard_hdf5=tmp_path / "h2.h5",
        peril="FL",
        skip_validate=True,
    )
    with pytest.raises(ValueError, match="Unknown peril"):
        run_tc_baseline_pipeline(cfg)

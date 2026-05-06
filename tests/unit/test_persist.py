from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock

import pandas as pd

from gucm.config import ELT_FILENAME, EP_FILENAME, METADATA_FILENAME
from gucm.impact.engine import ImpactResult
from gucm.outputs import persist


def _result() -> ImpactResult:
    elt = pd.DataFrame(
        {
            "event_id": [1],
            "event_name": ["a"],
            "year": [2000],
            "loss": [5.0],
            "loss_ratio": [0.05],
        }
    )
    ep_oep = pd.DataFrame({"return_period_yr": [10.0, 100.0], "loss": [10.0, 50.0]})
    ep_aep = pd.DataFrame({"return_period_yr": [10.0], "loss": [8.0]})
    return ImpactResult(elt=elt, aal=5.0, ep_oep=ep_oep, ep_aep=ep_aep, impact_obj=None)


def test_make_run_dir_creates_directory(tmp_path: Path) -> None:
    d = persist.make_run_dir(base=tmp_path, run_id="testrun1")
    assert d.is_dir()
    assert d.name == "testrun1"


def test_make_run_dir_duplicate_raises(tmp_path: Path) -> None:
    persist.make_run_dir(base=tmp_path, run_id="dup")
    try:
        persist.make_run_dir(base=tmp_path, run_id="dup")
    except FileExistsError:
        pass
    else:
        raise AssertionError("expected FileExistsError")


def test_write_outputs_roundtrip(tmp_path: Path) -> None:
    r = _result()
    meta = {"run_id": "x", "aal": 5.0, "extra": {}}
    persist.write_outputs(r, tmp_path, metadata=meta)
    assert (tmp_path / ELT_FILENAME).exists()
    assert (tmp_path / EP_FILENAME).exists()
    elt2 = pd.read_parquet(tmp_path / ELT_FILENAME)
    assert len(elt2) == 1
    ep2 = pd.read_parquet(tmp_path / EP_FILENAME)
    assert set(ep2["curve_type"]) == {"OEP", "AEP"}
    with (tmp_path / METADATA_FILENAME).open(encoding="utf-8") as f:
        m = json.load(f)
    assert m["aal"] == 5.0


def test_build_metadata_keys() -> None:
    exp = MagicMock()
    exp.gdf = pd.DataFrame({"value": [1.0, 2.0]})
    haz = MagicMock()
    haz.event_id = [1, 2]
    mat = MagicMock()
    mat.shape = (2, 5)
    haz.intensity = mat
    impf = MagicMock()
    meta = persist.build_metadata(
        run_id="rid",
        exposures=exp,
        hazard=haz,
        impf_set=impf,
        region="NA",
        aal=123.0,
        extra={"foo": "bar"},
    )
    assert meta["run_id"] == "rid"
    assert meta["n_exposure_pts"] == 2
    assert meta["n_events"] == 2
    assert meta["n_centroids"] == 5
    assert meta["region"] == "NA"
    assert meta["aal"] == 123.0
    assert meta["extra"]["foo"] == "bar"
    assert "climada_version" in meta
    assert "gucm_version" in meta

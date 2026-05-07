from __future__ import annotations

import numpy as np

from gucm._sparse_npz import SparseCatalog, read_event_peaks_npz, write_event_peaks_npz


def test_sparse_npz_roundtrip(tmp_path):
    rows = np.array([0, 1, 2], dtype=np.int16)
    cols = np.array([0, 1, 2], dtype=np.int16)
    vals = np.array([1.0, 2.0, 3.0], dtype=np.float32)
    event_ptr = np.array([0, 1, 3], dtype=np.int64)

    cat = SparseCatalog(
        peril_key="tc",
        peril_id=0,
        intensity_metric="m/s",
        grid_key="global_0p05_v1",
        climate_state_stream_id="abcd1234",
        event_id=np.array([0, 1], dtype=np.int32),
        year=np.array([0, 0], dtype=np.int32),
        event_ptr=event_ptr,
        rows=rows,
        cols=cols,
        vals=vals,
    )

    p = tmp_path / "event_peaks.npz"
    write_event_peaks_npz(p, cat)
    data = read_event_peaks_npz(p)

    assert data["peril_key"].item() == "tc"
    assert int(data["peril_id"]) == 0
    assert data["grid_key"].item() == "global_0p05_v1"
    assert data["climate_state_stream_id"].item() == "abcd1234"
    np.testing.assert_array_equal(data["event_ptr"], event_ptr)
    np.testing.assert_array_equal(data["rows"], rows)
    np.testing.assert_array_equal(data["cols"], cols)
    np.testing.assert_array_equal(data["vals"], vals)

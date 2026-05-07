from __future__ import annotations

import numpy as np

from gucm._sparse_npz import read_event_peaks_npz


def test_sparse_npz_contract_fixture():
    data = read_event_peaks_npz("tests/fixtures/event_peaks_fixture.npz")

    required = {
        "schema_version",
        "peril_key",
        "peril_id",
        "intensity_metric",
        "grid_key",
        "climate_state_stream_id",
        "event_id",
        "year",
        "event_ptr",
        "rows",
        "cols",
        "vals",
    }
    assert required.issubset(set(data.keys()))

    event_ptr = data["event_ptr"]
    assert event_ptr.ndim == 1
    assert event_ptr[0] == 0
    assert np.all(event_ptr[1:] >= event_ptr[:-1])
    assert event_ptr[-1] == data["vals"].shape[0]

    assert data["vals"].dtype == np.float32
    assert not np.isnan(data["vals"]).any()
    assert not np.isinf(data["vals"]).any()

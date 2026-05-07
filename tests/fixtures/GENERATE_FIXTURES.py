from __future__ import annotations

import numpy as np


def main() -> None:
    rows = np.array([0, 1, 2], dtype=np.int16)
    cols = np.array([0, 1, 2], dtype=np.int16)
    vals = np.array([1.0, 2.0, 3.0], dtype=np.float32)
    event_ptr = np.array([0, 1, 3], dtype=np.int64)

    np.savez_compressed(
        "event_peaks_fixture.npz",
        schema_version=np.array("1.0"),
        peril_key=np.array("tc"),
        peril_id=np.array(0, dtype=np.int32),
        intensity_metric=np.array("m/s"),
        grid_key=np.array("global_0p05_v1"),
        climate_state_stream_id=np.array("abcd1234"),
        event_id=np.array([0, 1], dtype=np.int32),
        year=np.array([0, 0], dtype=np.int32),
        event_ptr=event_ptr,
        rows=rows,
        cols=cols,
        vals=vals,
    )


if __name__ == "__main__":
    main()

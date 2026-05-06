from __future__ import annotations

import importlib.util
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np
import pytest
from scipy.sparse import csr_matrix

from gucm.hazard.tc import HazardSanityError, build_tc_hazard, load_tracks, sanity_check_hazard

_SKIP_CLIMADA = importlib.util.find_spec("climada") is None


@pytest.mark.skipif(_SKIP_CLIMADA, reason="climada optional extra not installed")
def test_load_tracks_uses_cache_when_file_exists(tmp_path: Path) -> None:
    """When HDF5 cache exists and ``force_reload`` is false, skip IBTrACS read."""
    cache_dir = tmp_path
    cache_dir.mkdir(parents=True, exist_ok=True)
    # Filename must match ``load_tracks`` cache naming for source/basin/years
    from gucm.hazard.tc import _cache_key_parts

    name = f"tc_tracks_{_cache_key_parts('IBTrACS', 'NA', (2000, 2001))}.hdf5"
    (cache_dir / name).write_bytes(b"fake")

    mock_tracks = MagicMock()
    with patch("climada.hazard.tc_tracks.TCTracks") as mock_tc:
        mock_tc.from_hdf5.return_value = mock_tracks
        out = load_tracks(None, basin="NA", years=(2000, 2001), cache_dir=cache_dir, force_reload=False)
        mock_tc.from_hdf5.assert_called_once()
    assert out is mock_tracks


@pytest.mark.skipif(_SKIP_CLIMADA, reason="climada optional extra not installed")
def test_load_tracks_force_reload_bypasses_cache(tmp_path: Path) -> None:
    cache_dir = tmp_path
    cache_dir.mkdir(parents=True, exist_ok=True)
    from gucm.hazard.tc import _cache_key_parts

    name = f"tc_tracks_{_cache_key_parts('IBTrACS', 'NA', (2000, 2001))}.hdf5"
    (cache_dir / name).write_bytes(b"fake")

    mock_tracks = MagicMock()
    mock_tracks.write_hdf5 = MagicMock()
    with patch("climada.hazard.tc_tracks.TCTracks") as mock_tc:
        mock_tc.from_hdf5 = MagicMock(side_effect=AssertionError("should not read cache"))
        mock_tc.from_ibtracs_netcdf.return_value = mock_tracks
        out = load_tracks(None, basin="NA", years=(2000, 2001), cache_dir=cache_dir, force_reload=True)
        mock_tc.from_ibtracs_netcdf.assert_called_once()
    assert out is mock_tracks


@pytest.mark.skipif(_SKIP_CLIMADA, reason="climada optional extra not installed")
def test_build_tc_hazard_calls_from_tracks() -> None:
    mock_haz = MagicMock()
    mock_haz.check = MagicMock()
    tracks = MagicMock()
    centroids = MagicMock()
    with patch("climada.hazard.TropCyclone") as mock_tc:
        mock_tc.from_tracks.return_value = mock_haz
        hz = build_tc_hazard(tracks, centroids, intensity_thres=0)
        mock_tc.from_tracks.assert_called_once()
        mock_haz.check.assert_called_once()
    assert hz is mock_haz


def test_sanity_check_passes_for_valid_hazard() -> None:
    class _H:
        intensity = csr_matrix(np.array([[50.0, 30.0], [40.0, 20.0]], dtype=float))

    diag = sanity_check_hazard(_H(), min_nonzero_pct=0.0)
    assert "max_wind_ms" in diag
    assert "events_nonzero_pct" in diag


def test_sanity_check_raises_on_zero_wind() -> None:
    class _H:
        intensity = csr_matrix(np.zeros((2, 2), dtype=float))

    with pytest.raises(HazardSanityError, match="zero"):
        sanity_check_hazard(_H(), min_nonzero_pct=0.0)


def test_sanity_check_raises_on_extreme_wind() -> None:
    class _H:
        intensity = csr_matrix(np.array([[200.0]], dtype=float))

    with pytest.raises(HazardSanityError, match="exceeds cap"):
        sanity_check_hazard(_H(), min_nonzero_pct=0.0)


def test_sanity_check_min_nonzero_pct_configurable() -> None:
    class _H:
        intensity = csr_matrix(np.array([[50.0, 0.0], [0.0, 0.0]], dtype=float))

    sanity_check_hazard(_H(), min_nonzero_pct=0.0)

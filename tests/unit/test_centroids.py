from __future__ import annotations

import pandas as pd
import pytest


def test_centroids_empty_exposure_raises() -> None:
    from gucm.hazard.centroids import centroids_from_exposures

    class _E:
        gdf = pd.DataFrame()

    with pytest.raises(ValueError, match="zero rows"):
        centroids_from_exposures(_E())


def test_centroids_buffer_deg_not_implemented() -> None:
    from gucm.hazard.centroids import centroids_from_exposures

    class _E:
        gdf = pd.DataFrame({"latitude": [1.0], "longitude": [2.0]})

    with pytest.raises(NotImplementedError):
        centroids_from_exposures(_E(), buffer_deg=0.1)


def test_centroids_grid_mode_not_implemented() -> None:
    from gucm.hazard.centroids import centroids_from_exposures

    class _E:
        gdf = pd.DataFrame({"latitude": [1.0], "longitude": [2.0]})

    with pytest.raises(NotImplementedError):
        centroids_from_exposures(_E(), res_deg=0.5)

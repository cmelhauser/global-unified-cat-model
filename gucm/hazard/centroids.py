from __future__ import annotations

from typing import Any


def centroids_from_exposures(
    exposures: Any,
    *,
    buffer_deg: float = 0.0,
    res_deg: float | None = None,
):
    """
    Build CLIMADA centroids aligned to exposure point locations.

    Grid expansion (`res_deg`, `buffer_deg`) is deferred — raise if requested.
    """
    from climada.hazard import Centroids

    if exposures.gdf is None or len(exposures.gdf) == 0:
        raise ValueError("Exposure has zero rows.")
    if buffer_deg != 0.0:
        raise NotImplementedError("buffer_deg != 0 is not implemented yet.")
    if res_deg is not None:
        raise NotImplementedError("res_deg grid mode is not implemented yet.")

    lat = exposures.gdf["latitude"].to_numpy(dtype=float)
    lon = exposures.gdf["longitude"].to_numpy(dtype=float)
    return Centroids.from_lat_lon(lat, lon)

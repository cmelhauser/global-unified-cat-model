from __future__ import annotations

from pathlib import Path

import numpy as np

from gucm.config import CACHE_DIR, GLOBAL_SEED
from gucm.hazard.registry import register


class HazardSanityError(RuntimeError):
    pass


def _cache_key_parts(source: str, basin: str | None, years: tuple[int, int] | None) -> str:
    b = basin if basin is not None else "ALL"
    if years is None:
        y = "years_ALL"
    else:
        y = f"{years[0]}-{years[1]}"
    safe_source = source.replace("/", "_")
    return f"{safe_source}_{b}_{y}"


def load_tracks(
    source: str | None = None,
    *,
    basin: str | None = None,
    years: tuple[int, int] | None = None,
    cache_dir: Path = CACHE_DIR,
    force_reload: bool = False,
):
    """Load IBTrACS tracks via CLIMADA, with optional HDF5 disk cache."""
    try:
        from climada.hazard.tc_tracks import TCTracks
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    np.random.seed(GLOBAL_SEED)
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_path = cache_dir / f"tc_tracks_{_cache_key_parts(source or 'IBTrACS', basin, years)}.hdf5"

    if cache_path.exists() and not force_reload:
        tracks = TCTracks.from_hdf5(str(cache_path))
        return tracks

    tracks = TCTracks.from_ibtracs_netcdf(provider=source, basin=basin, year_range=years)
    tracks.write_hdf5(str(cache_path))
    return tracks


def build_tc_hazard(tracks, centroids, *, intensity_thres: float = 0):
    """Compute `TropCyclone` footprints from tracks and centroids."""
    try:
        from climada.hazard import TropCyclone
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    tc_hazard = TropCyclone.from_tracks(
        tracks,
        centroids=centroids,
        intensity_thres=intensity_thres,
    )
    tc_hazard.check()
    return tc_hazard


def sanity_check_hazard(hazard, *, max_wind_cap: float = 110.0, min_nonzero_pct: float = 0.01):
    """Basic physical plausibility checks on a TC hazard."""
    mx = hazard.intensity.max()
    max_wind = float(mx) if mx is not None else 0.0

    mat = hazard.intensity.tocsr()
    nnz_per_event = np.diff(mat.indptr)
    nonzero_pct = float(np.mean(nnz_per_event > 0))

    if max_wind <= 0:
        raise HazardSanityError("Maximum intensity is zero everywhere.")
    if max_wind > max_wind_cap:
        raise HazardSanityError(f"Maximum intensity {max_wind:.1f} m/s exceeds cap {max_wind_cap}.")
    if nonzero_pct < min_nonzero_pct:
        raise HazardSanityError(
            f"Only {nonzero_pct:.1%} of events have a non-zero footprint "
            f"(threshold {min_nonzero_pct:.1%})."
        )

    return {"max_wind_ms": max_wind, "events_nonzero_pct": nonzero_pct}


@register("TC")
class TCHazardBuilder:
    """Registered TC hazard builder (IBTrACS tracks → ``TropCyclone``)."""

    peril_id = "TC"

    def build(
        self,
        centroids,
        *,
        track_source: str | None = None,
        basin: str | None = None,
        years: tuple[int, int] | None = None,
        cache_dir: Path = CACHE_DIR,
        force_reload: bool = False,
        intensity_thres: float = 0,
        **kwargs: object,
    ):
        _ = kwargs
        tracks = load_tracks(
            track_source,
            basin=basin,
            years=years,
            cache_dir=cache_dir,
            force_reload=force_reload,
        )
        return build_tc_hazard(tracks, centroids, intensity_thres=intensity_thres)

    def sanity_check(
        self,
        hazard,
        *,
        max_wind_cap: float = 110.0,
        min_nonzero_pct: float = 0.01,
        **kwargs: object,
    ) -> dict[str, float]:
        _ = kwargs
        return sanity_check_hazard(hazard, max_wind_cap=max_wind_cap, min_nonzero_pct=min_nonzero_pct)

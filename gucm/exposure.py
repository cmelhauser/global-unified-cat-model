from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import pandas as pd

from gucm.config import GLOBAL_SEED


class ExposureValidationError(ValueError):
    pass


ExposureFormat = Literal["csv", "parquet"]


@dataclass(frozen=True)
class ExposureSummary:
    n_rows: int
    lat_min: float
    lat_max: float
    lon_min: float
    lon_max: float
    value_min: float
    value_max: float
    impf_col: str
    impf_unique: int


def _infer_format(path: Path) -> ExposureFormat:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return "csv"
    if suffix in (".parquet", ".pq"):
        return "parquet"
    raise ExposureValidationError(f"Unsupported exposure file extension: {path.suffix}")


def validate_exposure_df(df: pd.DataFrame, *, peril: str = "TC") -> str:
    """
    Validate a minimal OED-compatible exposure table.

    Required columns:
      - latitude ([-90, 90])
      - longitude ([-180, 180])
      - value (>0)
      - impf_<PERIL> (int >= 1)

    Returns the derived impact-function column name (e.g. 'impf_TC').
    """
    impf_col = f"impf_{peril.upper()}"
    required = ("latitude", "longitude", "value", impf_col)

    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ExposureValidationError(f"Missing required columns: {missing}")

    # Null checks
    null_cols = [c for c in required if df[c].isna().any()]
    if null_cols:
        raise ExposureValidationError(f"Null values found in required columns: {null_cols}")

    lat = df["latitude"].astype(float)
    lon = df["longitude"].astype(float)
    val = df["value"].astype(float)

    if not ((lat >= -90) & (lat <= 90)).all():
        raise ExposureValidationError("Latitude out of range [-90, 90].")
    if not ((lon >= -180) & (lon <= 180)).all():
        raise ExposureValidationError("Longitude out of range [-180, 180].")
    if not (val > 0).all():
        raise ExposureValidationError("Exposure values must be strictly positive (> 0).")

    # impf col must be integer-ish >= 1
    impf = df[impf_col]
    if not pd.api.types.is_integer_dtype(impf):
        # allow e.g. 1.0 if all integral
        if not (pd.to_numeric(impf, errors="coerce").dropna() % 1 == 0).all():
            raise ExposureValidationError(f"{impf_col} must be integer-valued.")
    impf_num = pd.to_numeric(impf, errors="coerce")
    if impf_num.isna().any() or not (impf_num >= 1).all():
        raise ExposureValidationError(f"{impf_col} must be integers >= 1.")

    return impf_col


def load_exposure_df(
    path: Path | str,
    *,
    peril: str = "TC",
    seed: int = GLOBAL_SEED,
) -> tuple[pd.DataFrame, ExposureSummary]:
    """
    Load an exposure file and return (df, summary).

    Notes:
    - This does not require CLIMADA; it produces a validated tabular exposure.
    - `seed` is reserved for future deterministic sampling/subsetting.
    """
    _ = seed
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(str(p))

    fmt = _infer_format(p)
    if fmt == "csv":
        df = pd.read_csv(p)
    else:
        df = pd.read_parquet(p)

    impf_col = validate_exposure_df(df, peril=peril)

    summary = ExposureSummary(
        n_rows=int(len(df)),
        lat_min=float(df["latitude"].min()),
        lat_max=float(df["latitude"].max()),
        lon_min=float(df["longitude"].min()),
        lon_max=float(df["longitude"].max()),
        value_min=float(df["value"].min()),
        value_max=float(df["value"].max()),
        impf_col=impf_col,
        impf_unique=int(df[impf_col].nunique()),
    )
    return df, summary


def climada_exposures_from_validated_df(
    df: pd.DataFrame,
    *,
    peril: str = "TC",
    value_unit: str = "USD",
    ref_year: int | None = None,
):
    """
    Build a CLIMADA `Exposures` object from an already-loaded exposure dataframe.

    Requires optional dependencies: install with `pip install -e '.[climada]'`.
    """
    validate_exposure_df(df, peril=peril)
    try:
        import geopandas as gpd
        from climada.entity import Exposures
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    from datetime import datetime, timezone

    gdf = gpd.GeoDataFrame(
        df.copy(),
        geometry=gpd.points_from_xy(df["longitude"], df["latitude"]),
        crs="EPSG:4326",
    )
    exp = Exposures(gdf)
    exp.ref_year = ref_year if ref_year is not None else datetime.now(timezone.utc).year
    exp.value_unit = value_unit
    return exp


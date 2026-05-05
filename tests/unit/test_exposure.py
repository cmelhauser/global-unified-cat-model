from __future__ import annotations

import pandas as pd
import pytest

from gucm.exposure import ExposureValidationError, validate_exposure_df


def _minimal_valid_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "latitude": [25.0, 26.0],
            "longitude": [-80.0, -81.0],
            "value": [1_000_000.0, 2_000_000.0],
            "impf_TC": [1, 1],
        }
    )


def test_validate_exposure_df_ok() -> None:
    df = _minimal_valid_df()
    assert validate_exposure_df(df, peril="TC") == "impf_TC"


def test_validate_exposure_missing_column() -> None:
    df = _minimal_valid_df().drop(columns=["value"])
    with pytest.raises(ExposureValidationError, match="Missing required"):
        validate_exposure_df(df, peril="TC")


def test_validate_exposure_nonpositive_value() -> None:
    df = _minimal_valid_df()
    df.loc[0, "value"] = 0.0
    with pytest.raises(ExposureValidationError, match="strictly positive"):
        validate_exposure_df(df, peril="TC")


def test_validate_exposure_latitude_range() -> None:
    df = _minimal_valid_df()
    df.loc[0, "latitude"] = 91.0
    with pytest.raises(ExposureValidationError, match="Latitude"):
        validate_exposure_df(df, peril="TC")

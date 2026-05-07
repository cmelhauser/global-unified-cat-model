"""Unit tests for the mandatory ClimateState wiring on stochastic catalog stages."""

from __future__ import annotations

from dataclasses import replace

import pytest

from gucm.stage_args import StageArgs
from perils._stage_template import require_stage13_climate_state


def _valid_stage13() -> StageArgs:
    return StageArgs(
        run_id="r",
        peril_key="tc",
        stage="13",
        stage_name="generate_stochastic_catalog",
        n_years=2,
        dry_run=True,
        validate=False,
        skip_ml=False,
        seed=1,
        stage_dir="/tmp/stage",
        climate_state_stream_id="deadbeef",
        climate_state_year_entries=[
            {"year": 0, "fields_used": {"ENSO34": 0.1}},
            {"year": 1, "fields_used": {"ENSO34": -0.2}},
        ],
    )


def test_require_stage13_accepts_runner_shaped_payload() -> None:
    require_stage13_climate_state(_valid_stage13())


def test_require_stage13_rejects_wrong_stage_token() -> None:
    with pytest.raises(ValueError, match="only to stage 13"):
        require_stage13_climate_state(replace(_valid_stage13(), stage="12"))


def test_require_stage13_rejects_stream_id_and_length() -> None:
    with pytest.raises(ValueError, match="climate_state_stream_id"):
        require_stage13_climate_state(replace(_valid_stage13(), climate_state_stream_id=""))

    with pytest.raises(ValueError, match="climate_state_year_entries"):
        require_stage13_climate_state(replace(_valid_stage13(), climate_state_year_entries=None))

    with pytest.raises(ValueError, match="length"):
        require_stage13_climate_state(
            replace(
                _valid_stage13(),
                climate_state_year_entries=[{"year": 0, "fields_used": {"ENSO34": 0.1}}],
            ),
        )

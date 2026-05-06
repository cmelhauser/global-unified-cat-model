"""Full pipeline against real data (optional; not run in default CI)."""

from __future__ import annotations

import os

import pytest

pytestmark = pytest.mark.skipif(
    not os.environ.get("CLIMADA_DATA"),
    reason="Set CLIMADA_DATA=1 to enable IBTrACS-backed end-to-end pipeline tests.",
)


@pytest.mark.integration
def test_e2e_placeholder_for_future_full_run() -> None:
    """Reserved for a scripted Gulf/NA basin run once CI provides cached tracks."""
    assert os.environ.get("CLIMADA_DATA")

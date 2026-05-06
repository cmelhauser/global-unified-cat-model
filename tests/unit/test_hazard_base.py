from __future__ import annotations

import gucm.hazard.tc  # noqa: F401
from gucm.hazard.base import HazardBuilder
from gucm.hazard.registry import get_builder


def test_tc_builder_is_hazard_builder_instance() -> None:
    """Protocol conformance for the registered TC implementation."""
    b = get_builder("TC")()
    assert isinstance(b, HazardBuilder)
    assert b.peril_id == "TC"

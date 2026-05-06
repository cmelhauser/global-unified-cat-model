from __future__ import annotations

import gucm.hazard.tc  # noqa: F401 — side effect: register ``TC``
from gucm.hazard.base import HazardBuilder
from gucm.hazard.registry import get_builder, list_perils


def test_tc_is_registered() -> None:
    cls = get_builder("TC")
    assert cls is not None


def test_unknown_peril_raises() -> None:
    try:
        get_builder("NO_SUCH_PERIL")
    except KeyError as e:
        assert "NO_SUCH_PERIL" in str(e)
        assert "Registered" in str(e)
    else:
        raise AssertionError("expected KeyError")


def test_list_perils_contains_tc() -> None:
    assert "TC" in list_perils()


def test_registered_class_satisfies_protocol() -> None:
    builder = get_builder("TC")()
    assert isinstance(builder, HazardBuilder)

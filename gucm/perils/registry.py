"""Peril registry (stable public interface).

This module defines the set of perils in-scope for GUCM-H v1.0 and assigns stable
identifiers and intensity metrics.

The implementation plan requires orchestration to be registry-driven: pipeline runners
must iterate this registry rather than hard-coding peril lists.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PerilSpec:
    """Static specification for a peril stream in the hazard module."""

    peril_key: str
    peril_id: int
    intensity_metric: str
    climate_frequency_fields: tuple[str, ...]
    climate_severity_fields: tuple[str, ...]


PERILS: tuple[PerilSpec, ...] = (
    PerilSpec("tc", 0, "m/s", ("ENSO34",), ("ENSO34",)),
    PerilSpec("hail", 1, "mm", ("ENSO34",), ()),
    PerilSpec("flood", 2, "m", ("ENSO34",), ()),
    PerilSpec("wildfire", 3, "FRP", ("ENSO34",), ()),
    PerilSpec("drought", 4, "SPI", ("ENSO34",), ("ENSO34",)),
    PerilSpec("coastal", 5, "mm_SLR", ("ENSO34",), ()),
)


def peril_keys() -> list[str]:
    """Return peril keys in registry order."""

    return [p.peril_key for p in PERILS]

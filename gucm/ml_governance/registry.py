"""ML governance registry (Phase 1 scaffold).

Layer-4 ML components in GUCM-H must be governed: each model must declare a baseline,
validation design, tolerance, out-of-support detector, and fallback.

This module provides a minimal in-memory registry for those specifications.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class GovernanceSpec:
    """Governance metadata for a single ML component."""

    name: str
    baseline: Callable[..., Any]
    validation_spec: dict[str, Any]
    tolerance: dict[str, Any]
    detector: Callable[..., bool]
    fallback: Callable[..., Any]


class BaselineRegistry:
    """In-memory registry of governed ML components."""

    def __init__(self) -> None:
        self._specs: dict[str, GovernanceSpec] = {}

    def register(self, spec: GovernanceSpec) -> None:
        if spec.name in self._specs:
            raise ValueError(f"GovernanceSpec already registered: {spec.name}")
        self._specs[spec.name] = spec

    def get(self, name: str) -> GovernanceSpec:
        return self._specs[name]

    def names(self) -> list[str]:
        return sorted(self._specs.keys())


REGISTRY = BaselineRegistry()

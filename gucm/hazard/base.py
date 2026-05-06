from __future__ import annotations

from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class HazardBuilder(Protocol):
    """Protocol for peril-specific CLIMADA hazard construction."""

    peril_id: str

    def build(self, centroids: Any, **kwargs: Any) -> Any:
        """Return a CLIMADA ``Hazard`` (or subclass) for this peril."""

    def sanity_check(self, hazard: Any, **kwargs: Any) -> dict[str, float]:
        """Return diagnostic scalars; raise on critical failure."""

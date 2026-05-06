from __future__ import annotations

from typing import TypeVar

from gucm.hazard.base import HazardBuilder

T = TypeVar("T", bound=type[HazardBuilder])

_REGISTRY: dict[str, type[HazardBuilder]] = {}


def register(peril_id: str):
    """Decorator: ``@register("TC")`` on a ``HazardBuilder`` class."""

    def decorator(cls: T) -> T:
        key = peril_id.upper()
        _REGISTRY[key] = cls
        return cls

    return decorator


def get_builder(peril_id: str) -> type[HazardBuilder]:
    """Return the ``HazardBuilder`` class for ``peril_id``, or raise ``KeyError``."""
    key = peril_id.upper()
    if key not in _REGISTRY:
        raise KeyError(
            f"No hazard builder registered for peril {peril_id!r}. Registered: {sorted(_REGISTRY)}"
        )
    return _REGISTRY[key]


def list_perils() -> list[str]:
    return sorted(_REGISTRY)

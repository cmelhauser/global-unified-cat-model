"""Decorators for governed ML components."""

from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from typing import Any

from gucm.ml_governance.registry import REGISTRY


def governed_ml(name: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """
    Decorate an ML function so out-of-support queries route to fallback.

    The governance spec is looked up in :data:`gucm.ml_governance.registry.REGISTRY`.
    """

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            spec = REGISTRY.get(name)
            in_support = not spec.detector(*args, **kwargs)
            if not in_support:
                return spec.fallback(*args, **kwargs)
            return fn(*args, **kwargs)

        return wrapper

    return decorator

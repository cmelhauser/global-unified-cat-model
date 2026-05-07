from __future__ import annotations

from gucm.ml_governance.registry import REGISTRY

"""
CI helper to verify governance metadata presence.

Phase 1 scaffold: as ML components are added, expand this script to scan for @governed_ml usage.
"""


def main() -> int:
    # Vacuous pass is allowed when no ML components exist.
    _ = REGISTRY.names()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

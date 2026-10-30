#!/usr/bin/env python3
"""Cloud entrypoint stub for GUCM-H.

Real Fargate/ECS orchestration is deferred until an accepted GF5 Global Context
Contract and a compatible peril-local D2--D7 package authorize it.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from gucm_aws.config import load_default_config


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser: exactly one of ``--dry-run`` or ``--validate``."""
    p = argparse.ArgumentParser(description="GUCM-H AWS pipeline stub")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="Validate config and print status")
    mode.add_argument("--validate", action="store_true", help="Validate config only")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """Validate the configuration, print its status, and return the exit code."""
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    cfg = load_default_config()
    cfg.validate()
    if args.dry_run:
        print(f"aws dry-run ok region={cfg.region} cluster={cfg.cluster}")
    else:
        print(f"aws validation ok region={cfg.region} cluster={cfg.cluster}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

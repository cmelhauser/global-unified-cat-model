from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def _utc_now_iso() -> str:
    return (
        datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify environment for GUCM scripts.")
    parser.add_argument("--verbose", action="store_true", help="Print extra diagnostics.")
    args = parser.parse_args(argv)

    out_dir = Path(__file__).resolve().parents[1] / "data" / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "env_check.json"

    payload: dict[str, object] = {
        "timestamp_utc": _utc_now_iso(),
        "status": "UNKNOWN",
        "python_version": sys.version.split()[0],
    }

    try:
        if sys.version_info < (3, 10):
            raise RuntimeError(f"Python >= 3.10 required, found {sys.version.split()[0]}")

        # Import GUCM package (always)
        import gucm  # noqa: F401

        payload["gucm_version"] = getattr(gucm, "__version__", "unknown")

        # CLIMADA is optional until implementation begins; record status.
        try:
            import climada  # type: ignore

            payload["climada_available"] = True
            payload["climada_version"] = getattr(climada, "__version__", "unknown")
        except Exception as e:  # pragma: no cover
            payload["climada_available"] = False
            payload["climada_error"] = f"{type(e).__name__}: {e}"

        if args.verbose:
            print(f"Python: {payload['python_version']}")
            print(f"GUCM: {payload.get('gucm_version')}")
            if payload.get("climada_available"):
                print(f"CLIMADA: {payload.get('climada_version')}")
            else:
                print(f"CLIMADA: not available ({payload.get('climada_error')})")

        payload["status"] = "OK"

        out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
        print("✓ Environment verified")
        return 0
    except Exception as e:
        payload["status"] = "FAILED"
        payload["error"] = f"{type(e).__name__}: {e}"
        out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
        print(payload["error"], file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())


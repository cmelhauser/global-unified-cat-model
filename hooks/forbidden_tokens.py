from __future__ import annotations

import pathlib
import re
import sys

FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("vulnerability stage file", re.compile(r"14_build_vulnerability\.py\b")),
    ("loss fields", re.compile(r"\b(damage_ratio|ground_up_loss|insured_loss)\b")),
    (
        "inline constants assignment",
        re.compile(r"^\s*(NROWS_GLOBAL|NCOLS_GLOBAL|DX|LAT_MAX|LAT_MIN|LON_MIN|LON_MAX)\s*=", re.M),
    ),
]


def check_file(path: pathlib.Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        # If we can't read a file, skip it; pre-commit will surface IO issues separately.
        return []

    failures: list[str] = []
    for label, pat in FORBIDDEN_PATTERNS:
        if pat.search(text):
            failures.append(label)
    return failures


def main(argv: list[str]) -> int:
    paths = [pathlib.Path(p) for p in argv[1:]]
    bad: list[str] = []
    for p in paths:
        if not p.exists() or p.is_dir():
            continue
        failures = check_file(p)
        if failures:
            bad.append(f"{p}: {', '.join(failures)}")

    if bad:
        sys.stderr.write("Forbidden tokens detected:\n")
        sys.stderr.write("\n".join(bad) + "\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

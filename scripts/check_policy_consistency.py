#!/usr/bin/env python3
"""Policy / documentation consistency checks for GUCM-H."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    "CONTRIBUTING.md",
    "docs/PLAN.md",
    "docs/ARCHITECTURE.md",
    "docs/AGENT_OPERATING_MODEL.md",
    "docs/AGENT_HANDOFF.md",
    "docs/ai_instructions.md",
    "docs/DATA_AVAILABILITY.md",
    "docs/GIT_REMOTES.md",
    "docs/literature_review.md",
    "docs/methodology.md",
    "docs/research_corpus/README.md",
    "docs/decisions/README.md",
    "schemas/README.md",
    "scripts/_config.py",
    "run_pipeline.py",
)

REQUIRED_PHRASES = (
    ("AGENTS.md", "theonlymuffinbot"),
    ("AGENTS.md", "origin"),
    ("docs/GIT_REMOTES.md", "cmelhauser/global-unified-cat-model"),
    ("README.md", "v0.0.1"),
    ("docs/PLAN.md", "Research gate"),
    ("docs/ARCHITECTURE.md", "Sparse event contract"),
    ("docs/AGENT_OPERATING_MODEL.md", "single-writer"),
    ("docs/AGENT_HANDOFF.md", "Definition of ready"),
    ("scripts/_config.py", 'MODEL_VERSION = "0.0.1"'),
)


def collect_errors(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"missing required file: {rel}")

    for rel, phrase in REQUIRED_PHRASES:
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if phrase not in text:
            errors.append(f"{rel}: missing required phrase {phrase!r}")

    config = root / "scripts/_config.py"
    pyproject = root / "pyproject.toml"
    if config.is_file() and pyproject.is_file():
        version_py = config.read_text(encoding="utf-8")
        version_toml = pyproject.read_text(encoding="utf-8")
        m = re.search(r'MODEL_VERSION = "([^"]+)"', version_py)
        t = re.search(r'^version = "([^"]+)"', version_toml, re.M)
        if not m or not t or m.group(1) != t.group(1):
            errors.append("MODEL_VERSION and pyproject.toml version must match")

    return errors


def main(root: Path = ROOT) -> int:
    errors = collect_errors(root)
    if errors:
        print("Policy consistency FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("Policy consistency OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

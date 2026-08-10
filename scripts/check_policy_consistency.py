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
    "docs/PHASE_1_SYNTHESIS.md",
    "docs/RECENT_EVIDENCE_SYNTHESIS.md",
    "docs/DECISION_REGISTER.md",
    "docs/PILOT_DECISION_PACKAGE.md",
    "docs/PRE_DECISION_READINESS.md",
    "docs/EVIDENCE_SEARCH_MANIFEST.md",
    "docs/RESEARCH_PROTOCOL.md",
    "docs/VALIDATION_PRE_SPECIFICATION.md",
    "docs/UNCERTAINTY_TAXONOMY.md",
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
    ("docs/PHASE_1_SYNTHESIS.md", "Required owner decisions"),
    ("docs/RECENT_EVIDENCE_SYNTHESIS.md", "Decision gates reinforced"),
    ("docs/DECISION_REGISTER.md", "Current owner decisions"),
    ("docs/PILOT_DECISION_PACKAGE.md", "Acceptance checklist"),
    ("docs/PRE_DECISION_READINESS.md", "Go/no-go rule"),
    ("docs/EVIDENCE_SEARCH_MANIFEST.md", "Search and screening protocol"),
    ("docs/RESEARCH_PROTOCOL.md", "Phase 1 completion evidence"),
    ("docs/VALIDATION_PRE_SPECIFICATION.md", "Common rules"),
    ("docs/UNCERTAINTY_TAXONOMY.md", "Peril minimums"),
    ("docs/ARCHITECTURE.md", "Sparse event contract"),
    ("docs/AGENT_OPERATING_MODEL.md", "single-writer"),
    ("docs/AGENT_HANDOFF.md", "Definition of ready"),
    ("scripts/_config.py", 'MODEL_VERSION = "0.0.1"'),
)

LOCAL_MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
EXTERNAL_LINK_PREFIXES = ("#", "http://", "https://", "mailto:", "app://")


def collect_local_markdown_link_errors(root: Path) -> list[str]:
    """Return broken relative Markdown links without dereferencing the network."""
    errors: list[str] = []
    for path in root.rglob("*.md"):
        if any(part in {".git", ".venv", "data", "logs"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        for raw_target in LOCAL_MARKDOWN_LINK.findall(text):
            target = raw_target.strip().strip("<>").split(maxsplit=1)[0]
            target = target.split("#", maxsplit=1)[0]
            if not target or target.startswith(EXTERNAL_LINK_PREFIXES):
                continue
            if not (path.parent / target).exists():
                errors.append(f"broken local Markdown link: {path.relative_to(root)} -> {target}")
    return errors


def collect_corpus_index_errors(root: Path) -> list[str]:
    """Return corpus cards absent from the living literature index."""
    corpus = root / "docs/research_corpus"
    index = root / "docs/literature_review.md"
    if not corpus.is_dir() or not index.is_file():
        return []

    linked = set(re.findall(r"\(research_corpus/[^)#]+\.md\)", index.read_text(encoding="utf-8")))
    return [
        f"corpus card missing from literature index: {card.relative_to(corpus).as_posix()}"
        for card in corpus.rglob("*.md")
        if card.name != "README.md"
        and f"(research_corpus/{card.relative_to(corpus).as_posix()})" not in linked
    ]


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

    errors.extend(collect_local_markdown_link_errors(root))
    errors.extend(collect_corpus_index_errors(root))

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

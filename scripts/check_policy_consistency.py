#!/usr/bin/env python3
"""Policy / documentation consistency checks for GUCM-H."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "AUTHORS.md",
    "CITATION.cff",
    "LICENSE",
    ".zenodo.json",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "docs/MANUSCRIPT_ATTRIBUTION.md",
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
    "docs/DOCUMENTATION_REVIEW.md",
    "docs/ENVIRONMENT_LOCK.md",
    "docs/ai_instructions.md",
    "docs/DATA_AVAILABILITY.md",
    "docs/GIT_REMOTES.md",
    "docs/RELEASE_PROCESS.md",
    "docs/README.md",
    "docs/NEXT_STEPS.md",
    "docs/literature_review.md",
    "docs/methodology.md",
    "docs/research_corpus/README.md",
    "docs/decisions/README.md",
    "docs/decisions/0001-phase-1-evidence-gate.md",
    "docs/decisions/0002-global-retrospective-tc-wind-pilot-intent.md",
    "docs/decisions/0003-tc-wind-pilot-package-readiness.md",
    "docs/decisions/0004-global-foundation-resequencing.md",
    "docs/decisions/0005-gf3-descriptive-dependence-governance.md",
    "docs/decisions/0006-gf4a-synthetic-protocol-rehearsal.md",
    "docs/decisions/0007-gf1-global-variable-governance.md",
    "docs/decisions/0008-gf2-global-source-role-governance.md",
    "docs/decisions/0009-gf4dp01-package-preparation-authorization.md",
    "docs/decisions/0010-gf4dp01-h01-design-acceptance.md",
    "docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md",
    "docs/GLOBAL_FOUNDATION_PLAN.md",
    "docs/PERIL_DEPENDENCY_MAP.md",
    "docs/GF4_DP_01_REVIEW_PACKAGE.md",
    "docs/GF4_A_SYNTHETIC_REHEARSAL.md",
    "docs/GF4_DP_01_EXECUTION_MANIFEST.md",
    "docs/GF4_DP_01_H01_OWNER_REVIEW.md",
    "docs/GF4_DP_01_H01_ACCESS_AUDIT.md",
    "docs/GF4_DP_01_H01_LINEAGE_AUDIT.md",
    "docs/GF4_DP_01_H01_EXECUTION_DESIGN.md",
    "docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md",
    "docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md",
    "schemas/README.md",
    "scripts/_config.py",
    "scripts/gf4a_synthetic_rehearsal.py",
    "environment/osx-arm64-explicit.lock",
    "run_pipeline.py",
)

REQUIRED_PHRASES = (
    ("AGENTS.md", "theonlymuffinbot"),
    ("AGENTS.md", "origin"),
    ("AGENTS.md", "Decision 0010"),
    ("AGENTS.md", "Decision 0011"),
    ("AGENTS.md", "hard pre-execution hold"),
    ("AGENTS.md", "GF4_DP_01_EXECUTION_MANIFEST.md"),
    ("docs/GIT_REMOTES.md", "cmelhauser/global-unified-cat-model"),
    # Branch/tag/release structure: branch names must never encode a version,
    # because a branch and tag of the same name are an ambiguous git ref.
    ("docs/RELEASE_PROCESS.md", "vMAJOR.MINOR.PATCH"),
    ("docs/RELEASE_PROCESS.md", "Branch names now never encode a version"),
    ("docs/GIT_REMOTES.md", "RELEASE_PROCESS.md"),
    ("CONTRIBUTING.md", "RELEASE_PROCESS.md"),
    ("CONTRIBUTING.md", "`develop`"),
    ("AGENTS.md", "RELEASE_PROCESS.md"),
    ("docs/AGENT_HANDOFF.md", "RELEASE_PROCESS.md"),
    ("README.md", "v0.1.2"),
    ("README.md", "Decision 0010"),
    ("docs/PLAN.md", "Research gate"),
    ("docs/PLAN.md", "Decision 0010"),
    ("docs/PHASE_1_SYNTHESIS.md", "Required owner decisions"),
    ("docs/RECENT_EVIDENCE_SYNTHESIS.md", "Decision gates reinforced"),
    ("docs/DECISION_REGISTER.md", "Current owner decisions"),
    ("docs/DECISION_REGISTER.md", "Decision 0010"),
    ("docs/PILOT_DECISION_PACKAGE.md", "Acceptance checklist"),
    ("docs/PRE_DECISION_READINESS.md", "Go/no-go rule"),
    ("docs/PRE_DECISION_READINESS.md", "hard pre-execution hold"),
    ("docs/EVIDENCE_SEARCH_MANIFEST.md", "Search and screening protocol"),
    ("docs/RESEARCH_PROTOCOL.md", "Phase 1 completion evidence"),
    ("docs/VALIDATION_PRE_SPECIFICATION.md", "Common rules"),
    ("docs/UNCERTAINTY_TAXONOMY.md", "Peril minimums"),
    ("docs/ARCHITECTURE.md", "Sparse event contract"),
    ("docs/AGENT_OPERATING_MODEL.md", "single-writer"),
    ("docs/AGENT_HANDOFF.md", "Definition of ready"),
    ("docs/AGENT_HANDOFF.md", "Decision 0010"),
    ("docs/AGENT_HANDOFF.md", "GF4-A synthetic rehearsal record"),
    ("docs/AGENT_HANDOFF.md", "GF4_DP_01_EXECUTION_MANIFEST.md"),
    ("docs/AGENT_HANDOFF.md", "Development environment"),
    ("docs/DOCUMENTATION_REVIEW.md", "Review status: passed"),
    ("docs/GF4_DP_01_H01_OWNER_REVIEW.md", "owner pre-execution review package"),
    ("docs/GF4_A_SYNTHETIC_REHEARSAL.md", "Status: passed"),
    ("docs/ai_instructions.md", "hard pre-execution hold"),
    ("docs/ai_instructions.md", "GF4_DP_01_EXECUTION_MANIFEST.md"),
    ("docs/ENVIRONMENT_LOCK.md", "macOS ARM64"),
    ("environment/osx-arm64-explicit.lock", "@EXPLICIT"),
    ("docs/README.md", "Decision 0010"),
    ("docs/decisions/README.md", "0010 — GF4-DP-01 H01"),
    ("docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md", "Status: accepted"),
    ("scripts/_config.py", 'MODEL_VERSION = "0.2.0"'),
    # Licensing, attribution, and AI model-provenance identity must stay aligned
    # across every public-facing entry point.
    ("LICENSE", "MIT License"),
    ("AUTHORS.md", "theonlymuffinbot"),
    ("AUTHORS.md", "MIT License"),
    ("AUTHORS.md", "docs/MANUSCRIPT_ATTRIBUTION.md"),
    ("CITATION.cff", "docs/MANUSCRIPT_ATTRIBUTION.md"),
    ("docs/MANUSCRIPT_ATTRIBUTION.md", "composite collaboration"),
    ("README.md", "MANUSCRIPT_ATTRIBUTION.md"),
    ("README.md", "MIT License"),
    ("AGENTS.md", "MANUSCRIPT_ATTRIBUTION.md"),
    ("docs/ai_instructions.md", "MANUSCRIPT_ATTRIBUTION.md"),
    ("docs/AGENT_HANDOFF.md", "MANUSCRIPT_ATTRIBUTION.md"),
    ("docs/README.md", "MANUSCRIPT_ATTRIBUTION.md"),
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


def collect_release_metadata_version_errors(root: Path, version: str) -> list[str]:
    """Return citation/archive metadata whose recorded version drifts from the package."""
    errors: list[str] = []
    for rel, pattern in (
        ("CITATION.cff", r'^version:\s*"?([^"\s]+)"?\s*$'),
        (".zenodo.json", r'"version":\s*"([^"]+)"'),
    ):
        path = root / rel
        if not path.is_file():
            continue
        found = re.search(pattern, path.read_text(encoding="utf-8"), re.M)
        if not found or found.group(1) != version:
            errors.append(f"{rel}: version must match pyproject.toml version {version!r}")
    return errors


def collect_errors(root: Path = ROOT) -> list[str]:
    """Run every consistency check under ``root`` and return the failure messages (empty if clean)."""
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
        if t:
            errors.extend(collect_release_metadata_version_errors(root, t.group(1)))

    return errors


def build_parser() -> argparse.ArgumentParser:
    """Build the parser; the script takes no arguments and exists to give ``--help``."""
    return argparse.ArgumentParser(
        description=(
            "Check required files and phrases, local Markdown links, research-corpus "
            "indexing, and release-metadata versions. Prints every failure and exits 1 "
            "if any check fails. Reads the repository only; it never writes."
        )
    )


def main(root: Path = ROOT) -> int:
    """Print the check result and return 0 if the repository is consistent, else 1."""
    errors = collect_errors(root)
    if errors:
        print("Policy consistency FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("Policy consistency OK")
    return 0


if __name__ == "__main__":
    build_parser().parse_args()
    sys.exit(main())

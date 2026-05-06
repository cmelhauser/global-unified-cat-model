## Contributing to the Global Unified Catastrophe Model (GUCM)

Thank you for your interest in contributing. This document explains how to
submit changes and what standards the project holds contributors to. This
repository is currently **research-documentation-first** (with implementation
code added over time), so most contributions are edits to `docs/`.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Branch Workflow](#branch-workflow)
3. [Making Changes](#making-changes)
4. [Documentation standards](#documentation-standards)
5. [Submitting a Pull Request](#submitting-a-pull-request)
6. [Methodology Change Policy](#methodology-change-policy)

---

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). Be
respectful, constructive, and assume good faith.

---

## Branch Workflow

| Branch | Purpose |
|--------|---------|
| `main` | Stable |
| `codex/<name>` | AI-assisted or local work branches |
| `feature/<name>` | New features or methodology changes |
| `fix/<name>` | Bug fixes |
| `docs/<name>` | Documentation-only changes |

Base all new branches off `main` unless explicitly coordinating with the
maintainer. Keep branches focused; one concern per PR.

---

## Python code and CI

When changing `gucm/`, `scripts/`, or `tests/`:

1. Install dev tools: `pip install -e ".[dev]"` (requires **Python 3.10+** per `pyproject.toml`).
2. Lint: `ruff check gucm scripts tests` (this project does **not** use Pylint).
3. Tests: `pytest` — unit tests under `tests/unit/`; integration under `tests/integration/`. Several tests **skip** if the optional **`climada`** extra is missing (`pip install -e ".[climada]"` to run them). The **`integration`** pytest marker is reserved for workflows gated on `CLIMADA_DATA` or similar (see `.github/workflows/integration.yml`, manual dispatch).

GitHub Actions runs the same Ruff + pytest workflow on push and pull requests (see `.github/workflows/ci.yml`). A separate **manual** integration workflow is defined in `.github/workflows/integration.yml`.

---

## Making Changes

Before editing core methodology documents:

1. Read `README.md` for intended scope.
2. Start from `docs/Literature_and_methodology_review.md` to understand the
   architecture and review plan.
3. If changing the implementation roadmap, also read `docs/Implementation_Plan.md`.

---

## Documentation standards

- Prefer **precise citations** for claims about hazard science, climate trends,
  uncertainty, or model governance.
- When adding or changing links, prefer stable sources (journals, standards,
  official docs) and include enough context in the surrounding text so the link
  is not the only source of meaning.
- Keep filenames and cross-references consistent. Documents live under `docs/`
  and should link using `docs/...` paths.

---

## Submitting a Pull Request

1. Fork the repository and create your branch.
2. Make your changes and update any linked docs in the same PR.
3. If you add code, include a minimal test plan in the PR description.
4. Open a PR against `main`. Describe *what* changed and *why*.

PRs are merged by the maintainer after review. Expect comments on scientific
defensibility as well as clarity and reproducibility.

---

## Methodology Change Policy

This project is a scientific artifact. Changes that materially affect the
recommended modelling approach (e.g., event generation philosophy, uncertainty
taxonomy, dependence approach, climate conditioning) should include:

1. A citation or derivation supporting the change.
2. An update to the relevant section(s) in `docs/Literature_and_methodology_review.md`.
3. Any corresponding adjustments to `docs/Implementation_Plan.md`.


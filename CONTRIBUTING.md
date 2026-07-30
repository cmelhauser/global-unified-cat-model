## Contributing to the Global Unified Catastrophe Model (GUCM)

Thank you for your interest in contributing. This document explains how to
submit changes and what standards the project holds contributors to.

Active development happens on branch **`v0.0.1`**. The repository includes
methodology docs under `docs/` plus Phase 0–2 scaffolding (`gucm/`, `perils/`,
`tests/`, `run_pipeline.py`). All AI collaboration on this project is attributed
to the collaborator pseudonym **theonlymuffinbot** (see `AGENTS.md`).

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Branch Workflow](#branch-workflow)
3. [Making Changes](#making-changes)
4. [Python tooling and CI](#python-tooling-and-ci)
5. [Documentation standards](#documentation-standards)
6. [Submitting a Pull Request](#submitting-a-pull-request)
7. [Methodology Change Policy](#methodology-change-policy)

---

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). Be
respectful, constructive, and assume good faith.

---

## Branch Workflow

| Branch | Purpose |
|--------|---------|
| `v0.0.1` | **Active development** — default base for new work |
| `main` | Stable; updated when the maintainer merges from `v0.0.1` |
| `feature/<name>` | New features or methodology changes |
| `fix/<name>` | Bug fixes |
| `docs/<name>` | Documentation-only changes |

Base all new branches off `v0.0.1` unless the maintainer directs otherwise.
Keep branches focused; one concern per PR.

---

## Making Changes

Before editing core methodology or pipeline code:

1. Read `README.md` for scope and limitations.
2. Read `AGENTS.md` (non-negotiable engineering and science rules).
3. Use `docs/implementation_plan.md` for phase contracts and acceptance criteria.
4. Start from `docs/Literature_and_methodology_review.md` when changing methods.

---

## Python tooling and CI

Align with `pyproject.toml` (**Python ≥ 3.9**; conda env uses **3.11** via
`environment.yml`). Offline CI on every push/PR:

```bash
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
GUCM_TEST_OFFLINE=1 pytest -q
```

Pre-commit hooks (optional locally) are configured in `.pre-commit-config.yaml`
and include the forbidden-token check in `hooks/forbidden_tokens.py`.

---

## Documentation standards

- Prefer **precise citations** for claims about hazard science, climate trends,
  uncertainty, or model governance.
- When adding or changing links, prefer stable sources (journals, standards,
  official docs) and include enough context in the surrounding text so the link
  is not the only source of meaning.
- Keep filenames and cross-references consistent. Documents live under `docs/`
  and should link using `docs/...` paths.
- Attribute AI collaboration to **theonlymuffinbot**; do not name vendor model
  strings as authors or accountable contributors.

---

## Submitting a Pull Request

1. Create your branch from `v0.0.1`.
2. Make your changes and update linked docs/tests in the same PR.
3. Include a minimal test plan in the PR description (what you ran offline).
4. Open a PR targeting **`v0.0.1`**. Describe *what* changed and *why*.

PRs are merged by the maintainer after review. Expect comments on scientific
defensibility as well as clarity and reproducibility.

---

## Methodology Change Policy

This project is a scientific artifact. Changes that materially affect the
recommended modelling approach (e.g., event generation philosophy, uncertainty
taxonomy, dependence approach, climate conditioning) should include:

1. A citation or derivation supporting the change.
2. An update to the relevant section(s) in `docs/Literature_and_methodology_review.md`.
3. A `CHANGELOG.md` entry under `[Unreleased]` or the active version.

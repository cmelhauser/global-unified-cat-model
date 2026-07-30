# Documentation index (GUCM-H)

Active development is on branch **`v0.0.1`** (package `0.0.1`). The repo is
**manuscript-led with Phase 0–2 code scaffolding** (`gucm/`, `perils/`, `tests/`).
The reading order below matches the canonical order in `AGENTS.md`.

## Core documents

- `README.md`: Project scope, limitations, repository layout, branch workflow, and governance summary.
- `AGENTS.md`: Operating guide for humans and the AI collaborator **theonlymuffinbot** (non-negotiable rules).
- `CONTRIBUTING.md`: Branch workflow (`v0.0.1` base), CI commands, PR targets.
- `docs/pnas_unified_multipleril_article.md`: Draft PNAS-style manuscript describing the GUCM-H architecture and scientific rationale.
- `docs/Literature_and_methodology_review.md`: Literature review + methodology plan and reading list (hazard-only scope note included).
- `docs/implementation_plan.md`: Phase-by-phase implementation plan with explicit pipeline contracts, CI gates, and acceptance criteria.

## Notes

- The GUCM-H is a **hazard-only** module. Exposure, vulnerability, and financial loss analytics are intentionally out of scope for this repository.
- Earthquake/tsunami/volcanic perils are out of scope for the GUCM-H and should not appear in implementation phases.
- All AI collaboration is attributed to **theonlymuffinbot**.

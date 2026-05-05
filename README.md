# Global Unified Catastrophe Model (GUCM)

A research repository for designing a **Global Unified Catastrophe Model** for (re)insurance use cases, with an emphasis on a **modular, efficient hybrid modeling architecture** (physics + statistical/parametric + selectively constrained ML), explicit uncertainty treatment, and climate non-stationarity.

## What’s in this repo

- `docs/Literature_and_methodology_review.md`
  - Combined literature review + proposed methodology/architecture + exhaustive review plan (hazard → exposure → vulnerability → financial; dependence/correlation; uncertainty quantification; climate integration).
- `docs/Implementation_Plan.md`
  - A phased implementation plan for building a CLIMADA-first baseline and iterating toward a hybrid modular architecture.

## Intended scope (conceptual)

This work targets a unified, event-based catastrophe modeling platform that:

- **Separates concerns**: hazard, exposure, vulnerability, and financial terms as distinct (auditable) modules.
- **Supports multi-peril**: meteorological, geophysical, and climate-driven/emerging perils under a consistent interface.
- **Treats uncertainty as first-class**: aleatory vs epistemic, plus surrogate-model uncertainty and scenario uncertainty.
- **Addresses non-stationarity**: conditioning/perturbation to represent changing extremes under climate change.

## How to use these documents

- **Start here**: `docs/Literature_and_methodology_review.md`
  - Use the first half to align on the proposed architecture and the justification for a hybrid approach.
  - Use the second half as a checklist for deep dives, coverage validation, and an annotated reading sequence.

## Repository status

Currently this repo contains **research and methodology documents** (no implementation code yet). If/when an implementation is added, this README can be extended with:

- environment setup instructions
- a model/data directory layout
- example workflows (build event set → compute footprints → apply vulnerability → generate loss tables/EP curves)
- reproducibility/versioning conventions

## Citation

If you reference this work, cite the repository as:

> Global Unified Catastrophe Model (GUCM) — literature review and methodology notes, May 2026.

## License

This repository is licensed under the MIT License. See `LICENSE`.


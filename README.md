# Global Unified Catastrophe Model (GUCM)

A research repository for designing a **Global Unified Catastrophe Model** for (re)insurance use cases, with an emphasis on a **modular, efficient hybrid modeling architecture** (physics + statistical/parametric + selectively constrained ML), explicit uncertainty treatment, and climate non-stationarity.

## What’s in this repo

- `Detailed_Literature_and_Methodology.md`
  - A PhD-level literature review and a concrete proposed methodology/architecture for a GUCM (hazard → exposure → vulnerability → financial).
- `Research_Literature_and_Methodology_Review_Plan.md`
  - An exhaustive review plan and reading roadmap spanning hazard science, exposure, vulnerability/fragility, financial loss analytics, dependence/correlation, uncertainty quantification, and climate integration.

## Intended scope (conceptual)

This work targets a unified, event-based catastrophe modeling platform that:

- **Separates concerns**: hazard, exposure, vulnerability, and financial terms as distinct (auditable) modules.
- **Supports multi-peril**: meteorological, geophysical, and climate-driven/emerging perils under a consistent interface.
- **Treats uncertainty as first-class**: aleatory vs epistemic, plus surrogate-model uncertainty and scenario uncertainty.
- **Addresses non-stationarity**: conditioning/perturbation to represent changing extremes under climate change.

## How to use these documents

- **Start here**: `Detailed_Literature_and_Methodology.md`
  - Use this to align on the proposed architecture and the justification for a hybrid approach.
- **Then use**: `Research_Literature_and_Methodology_Review_Plan.md`
  - Use as a checklist for deep dives, coverage validation, and an annotated reading sequence.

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

License not yet specified. Add a `LICENSE` file to make reuse terms explicit.


# Global very-large-hail statistical reconstruction

**Record type:** method and uncertainty evidence; not a method adoption
**Peril:** severe convection/hail
**GUCM-H decision supported:** future hail target-definition, global-model transferability, and validation decision.

## Citation and access

Battaglioli, F., M. Taszarek, P. Groenemeijer, T. Púčik, and A. Rädler (2026),
*Contrasting trends in very large hail events and related economic losses across
the globe*, **Nature Geoscience**, 19, 52–58,
doi:[10.1038/s41561-025-01868-0](https://doi.org/10.1038/s41561-025-01868-0).
Published online 29 December 2025; the article is open access. The authors
provide figure/result material through [Zenodo](https://doi.org/10.5281/zenodo.17064885).

This is not a source-data licence clearance. The reconstruction uses ERA5 plus
regional lightning and hail observations; several regional observations named
by the study are proprietary or have access limitations, and ESWD remains
ineligible under the project’s existing access screen. The open result archive
may be suitable for audit after its terms are checked, but it cannot silently
become a GUCM-H primary input or independent validation set.

## Scope, data, and method relevance

- **Target/domain:** a global reconstruction of very large hail (VLH, at least
  5 cm) for 1950--2023. It applies an additive logistic-regression hazard model
  to ERA5 at 0.25 degrees and three-hourly resolution; it estimates probability
  of VLH rather than directly simulating a hailstone or observed swath.
- **Method:** the model combines a thunderstorm-probability component with the
  conditional probability of VLH given a thunderstorm, using environmental
  predictors. Training draws on observations from Europe, the United States,
  and Australia, with a lightning-distribution adjustment beyond those regions.
- **Candidate role:** evidence for a transparent, constrained statistical
  baseline family and for separately representing thunderstorm occurrence and
  conditional hail severity. It is not evidence that one trained relationship
  is valid globally.

## What is new relative to the existing hail cards

The existing corpus establishes that reports, MESH, and physical/radar proxies
are non-interchangeable and region-bound. This 2025/26 study is a current,
global-scale demonstration of an additive-regression approach, but also supplies
the decisive caveat: a model trained in three mid-latitude regions was extended
globally and is explicitly uncertain where regional climatologies are absent or
ERA5 is biased. It turns that caveat into a mandatory regional-transfer and
abstention test rather than a claim of global readiness.

## Validation, uncertainty, and limits

- The paper compares reconstructed seasonal/spatial behaviour with regional
  climatologies, but that is not sufficient independent global validation for
  GUCM-H. Pre-register leave-region-out and blocked-year validation where
  legally compatible independent observations exist; report unvalidated regions
  separately rather than pooling scores.
- The target is VLH exceedance (at least 5 cm), not all-hail occurrence,
  maximum diameter, radar MESH, or an event footprint. A future hazard decision
  must choose one target and must not map this probability to a different hail
  variable without an accepted observation/uncertainty model.
- The study sums three-hour probabilities with an independence assumption. Any
  GUCM-H event catalogue would instead need an explicitly tested temporal and
  spatial clustering/object rule; otherwise it risks treating one storm as many
  independent events.
- ERA5 does not explicitly simulate hail. Reanalysis resolution, report
  scarcity, observation-network geography, regional extrapolation, and the
  model’s training regions are structural uncertainty dimensions. The study’s
  economic-loss analysis is out of scope and must not be carried into this
  hazard-only project.

## Non-adoption gate

This record retains an additive-regression environment model as an
**UNSELECTED** candidate. An owner decision must set the hazard target,
observation/terms eligibility, regional transfer/OOD boundary, event-clustering
rule, held-out regions/years, acceptance tolerances, and baseline fallback
before implementation.

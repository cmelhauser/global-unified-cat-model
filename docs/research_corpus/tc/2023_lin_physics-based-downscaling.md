# Open-source physics-based tropical-cyclone downscaling

**Record type:** method evidence; not a method adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` candidate physics/statistics baseline and reproducibility criteria.

## Citation and access

Lin, J., R. Rousseau-Rizzi, C.-Y. Lee, and A. Sobel (2023), *An Open-Source,
Physics-Based, Tropical Cyclone Downscaling Model With Intensity-Dependent
Steering*, **Journal of Advances in Modeling Earth Systems**, 15,
e2023MS003686, doi:[10.1029/2023MS003686](https://doi.org/10.1029/2023MS003686).
The publisher identifies the article as open access; a public preprint is also
available from [arXiv](https://arxiv.org/abs/2302.09455). This card does not
redistribute either work.

The research code is described as open source, but that fact does **not** clear
its code, dependency, forcing-data, or output licences for GUCM-H. Before any
evaluation or reuse, record the exact repository revision, licence, environment,
all forcing-product terms, and checksums in the controlled inventory.

## Scope, data, and method relevance

- **Domain and inputs:** the work presents a global, random-seeding,
  physics-based downscaling framework using gridded atmosphere/ocean conditions
  and historical TC information for climatological comparison. It updates the
  steering representation to depend on storm intensity and includes potential
  intensity and ventilation parameterizations.
- **Candidate role:** a reproducible, physically constrained comparator to a
  historical resampling/statistical baseline. It is evidence that an explicit
  large-scale-environment-to-event pathway can be evaluated without making a
  neural model the first TC implementation.
- **Not an input authorization:** neither the paper nor its code selects
  ERA5, a climate model, IBTrACS agency fields, wind radii, a grid, or a
  footprint formulation for GUCM-H. The cited public research artifact is not a
  production data product.

## What is new relative to the existing TC cards

The existing TC synthesis retains synthetic tracks plus deterministic
intensity/downscaling as a general option. This newer, openly described global
implementation makes that option decision-testable: it separates a
physics-based baseline from later ML work and identifies intensity-dependent
steering and complete forcing/code provenance as specific comparison axes. It
does not resolve the existing absence of an accepted global independent
wind-footprint validation dataset.

## Validation, uncertainty, and limits

- Treat the reported reproduction of climatological properties as *method
  evidence*, not validation transferred to GUCM-H. Pre-register disjoint
  basin-season/year holdouts and compare occurrence, genesis, track density,
  lifetime, intensity, landfall, and—only where observed—size/radii against a
  non-downscaled historical/statistical baseline.
- Score extremes, not merely mean climatology, and report results by basin,
  observing era, and landfall/ocean stratum. No six-hour segment from a held-out
  storm may inform parameter or feature selection.
- Random seeding, environmental reanalysis/model bias, intensity and
  ventilation parameterization, and unresolved inner-core processes are
  structural uncertainty sources. A successful track/intensity comparison does
  not validate a gridded surface-wind footprint.
- The article itself identifies uncertainty over the dominant control on
  precursor-disturbance frequency and intensification. Therefore, parameter
  sensitivity and a declared fallback to the simpler statistical baseline are
  decision requirements, not optional refinements.

## Non-adoption gate

`TC-01` must approve the output quantity, forcing set and terms, code revision,
calibration/holdout partitions, comparison metrics/tolerances, and an
independent validation route for any wind field before this option can be
implemented. It remains **UNSELECTED**.

# ERA5-Land drought-input governance and revision controls

## Bibliographic and access record

European Centre for Medium-Range Weather Forecasts (ECMWF), *ERA5-Land data
documentation*, accessed 2026-08-09; current documentation includes updates
through 2024. [https://confluence.ecmwf.int/pages/viewpage.action?pageId=140385202](https://confluence.ecmwf.int/pages/viewpage.action?pageId=140385202).
For the underlying dataset, see Muñoz-Sabater, J., et al. (2021),
“ERA5-Land: a state-of-the-art global reanalysis dataset for land
applications,” *Earth System Science Data*, 13, 4349–4383,
[https://doi.org/10.5194/essd-13-4349-2021](https://doi.org/10.5194/essd-13-4349-2021).

ECMWF documents CDS/API access and requires attribution under the applicable
Copernicus licence. A production decision must re-check the current CDS terms,
dataset identifier, access/registration conditions, requested representation,
retrieval date, and version/`expver`; no public-access assertion substitutes
for that audit.

## Scope and evidence

- **Peril/domain:** global land-surface reanalysis fields relevant to drought
  candidates (soil water, runoff, evaporation, meteorological forcing), from
  January 1950 to near present. It is a model simulation driven by ERA5 forcing,
  not a direct global observation of drought.
- **Inputs/public status:** the final ERA5-Land product uses final ERA5 forcing;
  ERA5-Land-T is close-to-real-time and is later overwritten by consolidated
  data. The documentation identifies one high-resolution realization and
  directs users to the coarser ERA5 ensemble for uncertainty information.
- **Candidate role:** an input sensitivity member, a reproducible
  physics/statistics baseline source, or a comparison reference after explicit
  revision and dependence controls. It is not selected as an input or as
  independent validation.

## What this adds beyond existing drought evidence

Existing cards cover SPEI as a general method and ERA5-derived GDO indicators
as a benchmark. This record adds operationally decisive provenance facts:
ERA5-Land's final-versus-near-real-time replacement, its single-realisation
uncertainty limitation, a documented 2024 error affecting global monthly
accumulated fields for September 2022–February 2024, and a documented
potential-evaporation definition distinction from ERA5. These are reasons to
version and freeze data rather than assume reanalysis is static.

## Candidate method options — all unselected

1. Use a declared ERA5-Land variable set as one member of a drought-state
   sensitivity ensemble, with a separate observation/reanalysis family as a
   comparator.
2. Derive transparent soil-moisture/runoff/evaporation anomaly baselines while
   preserving physical variable identity instead of presenting them as an
   observed drought truth.
3. Use final data for retrospective evaluation and reserve ERA5-Land-T only
   for a later latency/operational study, with frozen as-of archives.

No variable, depth, aggregation, PET formulation, anomaly baseline, bias
correction, grid, source role, or drought method is selected.

## Validation implications

- ERA5-Land shares ERA5 forcing with ERA5-derived indicators; it cannot be
  treated as independent validation for an ERA5 or ERA5-Drought driven model.
- Separate consolidated data from ERA5-Land-T and use as-of-date snapshots in
  simulated operations. Apply temporal and hydroclimatic spatial blocking, not
  random gridded splits.
- Require an explicit data-quality rule for the documented September 2022 to
  February 2024 monthly accumulated-field issue. Reproduce corrected values
  only from the documented alternative representation, never by silently
  mixing affected and corrected series.
- Compare drought-state performance with independent public observation
  families where feasible, and stratify by snow/ice, irrigated, arid, complex
  terrain, and data-sparse regions.

## Assumptions, uncertainty, and limitations

- ERA5-Land runs without land data assimilation but observations influence it
  indirectly through ERA5 forcing; it must not be labeled observation-independent.
- Product resolution or a download grid is not observation resolution, and the
  lone high-resolution realization does not quantify all structural uncertainty.
- The documentation distinguishes ERA5-Land potential evaporation (open-water
  assumption) from ERA5 potential evaporation (well-watered agricultural-land
  assumption). This makes a silent substitution invalid for SPEI-like methods.
- Final, preliminary, and corrected data can differ. Acquisition manifests
  need retrieval timestamp, version/`expver`, product stream, aggregation
  convention, and issue-policy fields.

## GUCM-H decision supported

Supports a future **drought reanalysis-input, revision, and independence
decision**. It must specify variable/aggregation semantics, final versus NRT
policy, known-issue handling, uncertainty representation, external validation
family, and provenance manifest. No data product or method is adopted.

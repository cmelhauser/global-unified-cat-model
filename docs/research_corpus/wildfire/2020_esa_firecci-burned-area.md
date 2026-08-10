# ESA FireCCI global burned-area products and reference data

## Bibliographic and access record

European Space Agency Climate Change Initiative (accessed 2026-08-09), *Fire
ECV / FireCCI*. [https://climate.esa.int/en/projects/fire/](https://climate.esa.int/en/projects/fire/).
The project page lists product-specific citations, including Lizundia-Loiola
et al. (2020), “A spatio-temporal active-fire clustering approach for global
burned area mapping at 250 m from MODIS data,” *Remote Sensing of Environment*,
236, 111493, [https://doi.org/10.1016/j.rse.2019.111493](https://doi.org/10.1016/j.rse.2019.111493), and documents the Burned Area Reference Database (BARD).

The page describes global pixel and gridded products, confidence/error fields,
and public catalogue links. Exact product-level terms, catalogue access, version,
and redistribution conditions must be checked in the controlled data inventory
before a dataset is accepted as a GUCM-H primary input or validation source.

## Scope and evidence

- **Peril/domain:** global satellite burned area. The page describes pixel
  products (including detection date, confidence, and land cover) and gridded
  products that include burned-area sum, standard error, burnable/observed
  fractions, and land-cover classes.
- **Candidate role:** an alternate global burned-area product for calibration or
  independent validation; BARD is a candidate reference-perimeter source. Roles
  must be mutually declared to avoid data leakage.
- **Public status:** public project/catalogue presentation, subject to a
  product-specific access/licence audit.

## Candidate roles and method options — not selected

- Compare event footprints inferred from a FireCCI pixel product with MCD64A1,
  rather than assuming any single satellite product is truth.
- Carry product confidence, standard error, observed-area fraction, and
  burnable-area fraction into observation/provenance metadata or sensitivity
  analysis.
- Consider a reference-database evaluation where licensing and independence are
  verified; do not select FireCCI as the canonical target in this card.

## Validation implications

- Use BARD/reference perimeters only after verifying that they were not used to
  train or tune the evaluated FireCCI product or the GUCM-H model for the same
  cases.
- Make product-comparison strata explicit: biome, fire size, region, year,
  observation completeness, and aggregation window.
- Independent evaluation must retain no-overlap at the event level, not merely
  at the raster-cell level.

## Assumptions, uncertainty, and limitations

- ESA explicitly frames error characterization and validation as product
  requirements; uncertainty is therefore a first-class input, not an optional
  post-processing note.
- Satellite burned-area products can differ by sensor, algorithm, temporal
  coverage, small-fire detection, cloud/smoke conditions, and land cover.

## GUCM-H decision supported

Supports a future **burned-area product-comparison, validation independence,
and observation-uncertainty metadata decision**. It does not choose a product or
fire-spread model.

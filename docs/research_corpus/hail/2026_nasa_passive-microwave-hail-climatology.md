# NASA Passive Microwave Hail Climatology Data Products V1

**Record type:** public-product and product-status evidence; not a method adoption
**Peril:** severe convection/hail
**GUCM-H decision supported:** future global observation-role and validation eligibility decision.

## Citation and access

NASA Marshall Space Flight Center / Global Hydrometeorology Resource Center
(accessed 2026-08-09), *Passive Microwave Hail Climatology Data Products V1*,
identifier `10.5067/MODEL/DATA101`,
[official catalogue record](https://data.nasa.gov/dataset/passive-microwave-hail-climatology-data-products-v1-95480).
The catalogue declares public access, points to NASA government-works licensing,
and was modified on 15 June 2026. It describes NetCDF-3 files and map products
covering 1 January 1998 through 31 March 2025 (the TRMM-specific product ends
30 September 2014).

The catalogue also displays “other-license-specified.” Before download or use,
the data-inventory owner must preserve the collection landing page, exact file
URL/version, NASA Earthdata/GHRC terms and access requirements, retrieval date,
checksum, and any citation/attribution requirement. The public catalogue is
strong evidence of availability, not a substitute for a file-level terms audit.

## Scope, data, and method relevance

- **Product:** gridded estimates of annual severe-hailstorm occurrence frequency
  retrieved from satellite-borne passive-microwave imagery, with near-global
  spatial metadata (89° S--89° N) and product-specific mission periods.
- **Candidate role:** global, observation-family-diverse climatological
  comparison or stratification source. It may help test whether an
  environment-based model places relative activity in plausible regions where
  radar/report coverage is poor.
- **Not a truth field:** it is a climatology/retrieval product, not a direct
  hailstone measurement, continuous event catalogue, radar MESH equivalent, or
  universally sampled daily validation target. It cannot alone train or validate
  event footprints or maximum diameter.

## What is new relative to the existing hail cards

Existing hail cards identify U.S. regional radar/report evidence and the
absence of an eligible open European report dataset. This current NASA product
adds a public, satellite-based global comparison family and documents a material
coverage status: as of the current catalogue, data end in March 2025 rather
than extending to the present. Its distinct retrieval physics is useful for
triangulation, but its temporal sampling and retrieval limitations mean it
cannot erase the lack of global ground truth.

## Validation, uncertainty, and limits

- Align scores to the product’s annual-frequency target and declared severe-hail
  definition. Evaluate overlapping complete years only, account for each
  satellite mission’s coverage/sampling, and retain a mission/period indicator;
  never treat missing orbital sampling as no hail.
- Do not tune and validate against the same satellite product. If used in model
  calibration, reserve disjoint years/regions and add an independent observation
  family (for example, pre-approved radar or reports) in their valid domains.
- Passive-microwave retrieval sees storm ice signatures indirectly and can be
  affected by overpass timing, spatial footprint, mixed convection, and its
  severe-hail retrieval assumptions. It has limited power to establish local
  hail diameter, timing, or a sparse event swath.
- The coverage end date, collection revision, and source mission differences are
  provenance variables. A future update must be treated as a new input version
  and checked for backfill/reprocessing before mixing it with prior results.

## Non-adoption gate

NASA’s product is a **UNSELECTED** candidate comparison source. The owner must
approve its exact role, file-level terms, target/threshold alignment,
mission-aware validation design, and how it combines with independent regional
observations before any implementation or data retrieval.

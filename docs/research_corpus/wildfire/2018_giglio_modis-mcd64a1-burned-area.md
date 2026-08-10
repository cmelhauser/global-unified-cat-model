# MODIS MCD64A1 Collection 6/6.1 burned area

## Bibliographic and access record

Giglio, L., L. Boschetti, D. Roy, M. Humber, and C. O. Justice (2018), “The
Collection 6 MODIS Burned Area Mapping Algorithm and Product,” *Remote Sensing
of Environment*, 217, 72–85. [https://doi.org/10.1016/j.rse.2018.08.005](https://doi.org/10.1016/j.rse.2018.08.005).
NASA’s product page and user-guide links are available at
[https://modis-land.gsfc.nasa.gov/burn.html](https://modis-land.gsfc.nasa.gov/burn.html).

The product page describes global monthly 500 m MCD64A1 burned area and links
to its data-access provider. It is a NASA public data product, but the controlled
data inventory must record the exact LP DAAC/Earthdata access route, registration
requirements, licence/terms, collection version, and retrieval manifest before
it is accepted as GUCM-H input.

## Scope and evidence

- **Peril/domain:** global satellite-observed burned area; the source describes
  daily 500 m surface reflectance combined with 1 km active-fire observations in
  its mapping algorithm.
- **Candidate data role:** historical event-footprint/area calibration and
  validation candidate, not a direct observation of ignition, fireline
  intensity, suppression, or building damage.
- **Public status:** publicly distributed by NASA; exact operational access and
  terms remain a data-inventory acceptance check.

## Candidate roles and method options — not selected

- Build historical sparse burned-area event footprints from monthly product
  dates, with an explicitly documented event-segmentation rule.
- Compare a weather-only fire-danger baseline, a weather-plus-fuel proxy model,
  and a conditional burned-area occurrence/size statistical model against this
  target.
- Use MCD64A1 only as a calibration target or only as one benchmark source;
  neither role is selected here.

## Validation implications

- Do not claim independent validation when the product is used to fit event
  frequency, footprint, or threshold parameters. Hold out times/regions and use
  a different product or reference-perimeter source for independent evaluation.
- Report accuracy by biome, fire-size class, season, cloud/observation context,
  and event aggregation rule; pixel accuracy alone is not adequate for sparse
  event catalogs.
- Preserve product collection/version and quality flags, and quantify effects of
  temporal compositing on event timing.

## Assumptions, uncertainty, and limitations

- The algorithm combines reflectance and active-fire observations; omitted small
  burns, cloud/smoke effects, and changes in sensor/algorithm behavior can make
  a target non-uniform across regions and time.
- Burned area is not interchangeable with fire intensity or emissions. It does
  not encode exposure or loss and must remain a hazard-only quantity.

## GUCM-H decision supported

Supports a future **global burned-area target and event-segmentation decision**,
including a declared calibration-versus-validation role and quality-flag policy.
No product, resolution, or wildfire method is adopted.

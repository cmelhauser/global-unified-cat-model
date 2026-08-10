# NASA FIRMS MODIS/VIIRS active-fire detections

## Bibliographic and access record

NASA Earthdata / LANCE FIRMS (accessed 2026-08-09), *FIRMS Active Fire Data*.
[https://firms.modaps.eosdis.nasa.gov/active_fire/](https://firms.modaps.eosdis.nasa.gov/active_fire/).
NASA’s FIRMS documentation states that it distributes MODIS and VIIRS active
fire data; its download README documents global and regional text files and
notes that archive access may require NASA Earthdata Login:
[README PDF](https://nrt4.modaps.eosdis.nasa.gov/archive/FIRMS/README.pdf).

FIRMS is publicly distributed NASA data, but an accepted data-inventory row must
identify the exact standard-versus-near-real-time product, collection/sensor,
licence/terms, access credentials, latency, replacement policy, and retrieval
manifest. Near-real-time data must not be treated as immutable archive truth.

## Scope and evidence

- **Peril/domain:** global satellite thermal anomalies / active-fire detections
  from MODIS and VIIRS. A detection is not a complete fire perimeter or a burned
  area measurement.
- **Candidate roles:** event-start/activity timing evidence, a covariate, or a
  complementary validation diagnostic for models fitted to an independent
  burned-area product.
- **Public status:** public distribution with documented access workflow; exact
  operational terms remain subject to the data-access decision.

## Candidate roles and method options — not selected

- Derive sparse active-fire clusters as a timing/activity signal, with sensor,
  confidence, acquisition time, and detection product retained in provenance.
- Compare a weather-danger-to-activity baseline with a weather-to-burned-area
  baseline, rather than assuming detections measure final footprint.
- Use standard archived detections for historical analysis and reserve NRT
  products for eventual operations testing; no role is selected here.

## Validation implications

- Do not use detections to both define events and claim independent validation
  for the same activity target. Predefine sensor/product/period non-overlap or
  use a separate final burned-area/reference-perimeter target.
- Stratify by sensor, local overpass timing, biome, fire size, cloud/smoke,
  season, and day/night availability; omission and commission are not uniform.
- Record NRT-to-standard replacement behavior and evaluate only a frozen,
  versioned archive for reproducible historical scores.

## Assumptions, uncertainty, and limitations

- Thermal detections reflect sensor sampling and algorithm thresholds; they may
  miss small, obscured, cool, or between-overpass activity and can differ across
  sensors.
- Active fire, final burned area, fireline intensity, and loss are different
  quantities. GUCM-H remains hazard-only.

## GUCM-H decision supported

Supports the future **active-fire observation-role and archive-freeze decision**:
choose whether detections are an event-timing feature, calibration target, or
independent diagnostic; specify standard product, sensor handling, and
non-leakage validation rules. No source is accepted yet.

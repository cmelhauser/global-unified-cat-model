# Public data availability (controlled inventory)

Only free / publicly accessible primary inputs are in scope. This inventory is
the authoritative planning index; it is not approval to download or use a
product. A product becomes eligible only through a linked accepted decision
record and a corpus-backed method/validation plan.

## Required fields for every candidate

| Field | Requirement |
|---|---|
| Product ID/version | Stable provider name, release/version, and collection ID where available |
| Publisher and citation | Official publisher plus citable landing page/DOI |
| Access and licence | Public endpoint/API, authentication requirements, and reuse terms |
| Coverage | Native spatial/temporal coverage, cadence, latency, and record period |
| Role | Primary hazard input, calibration, independent validation, or context only |
| Controls | Checksums/version pinning, known gaps, and data-retention expectation |
| Decision | Linked decision record; `candidate` until explicitly accepted |

## NWP / reanalysis

| Product | Provider | Proposed role | Status |
|---------|----------|---------------|--------|
| ERA5 / ERA5-Land | ECMWF / Copernicus CDS | Shared physical backbone candidate | Candidate — fields pending |
| GFS / NAM archives | NOAA | Forecast/conditioning candidate | Candidate — fields pending |

## Observations (hazard inputs vs validation)

| Product | Provider | Proposed role | Status |
|---------|----------|---------------|--------|
| MRMS / MYRORSS / GridRad | NOAA / NCAR | Convective hazard candidate | Candidate — fields pending |
| IBTrACS / HURDAT2 | NOAA | TC track candidate | Candidate — fields pending |
| METAR / ASOS | NOAA | Station validation candidate | Candidate — fields pending |
| Satellite precip / fire | NASA / partners | Flood/wildfire candidate | Candidate — fields pending |
| GloFAS / open gauge networks | Copernicus / national | Flood validation candidate | Candidate — fields pending |
| MTBS | USGS | Burned-area candidate | Candidate — fields pending |

## Explicitly excluded

Paywalled commercial catalogs, proprietary vulnerability curves, and non-public
exposure inventories.

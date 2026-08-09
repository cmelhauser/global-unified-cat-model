# Public data availability (draft inventory)

Only free / publicly accessible primary inputs are in scope. Fill product IDs,
access APIs, licences, and citation strings during Phase B.

## NWP / reanalysis

| Product | Provider | Role | Access |
|---------|----------|------|--------|
| ERA5 / ERA5-Land | ECMWF / Copernicus CDS | Shared physical backbone | `cdsapi` |
| GFS / NAM archives | NOAA | Optional forecast/conditioning | NOMADS / AWS Open Data |

## Observations (hazard inputs vs validation)

| Product | Provider | Role |
|---------|----------|------|
| MRMS / MYRORSS / GridRad | NOAA / NCAR | Radar-derived convective hazard (hail path) |
| IBTrACS / HURDAT2 | NOAA | TC tracks (hazard input) |
| METAR / ASOS | NOAA | Station validation only |
| Satellite precip / fire (e.g. IMERG, MODIS, GFED) | NASA / partners | Flood/wildfire inputs or validation |
| GloFAS / open gauge networks | Copernicus / national | Flood validation / proxies |
| MTBS | USGS | Burned area (wildfire calibration/validation) |

## Explicitly excluded

Paywalled commercial catalogs, proprietary vulnerability curves, and non-public
exposure inventories.

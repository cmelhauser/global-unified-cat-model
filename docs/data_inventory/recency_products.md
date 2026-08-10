# Recency-pass product audit

Status: research leads only; every role is **UNASSIGNED**
Access review: 2026-08-09
AI contributor: theonlymuffinbot

This register captures public-product leads introduced by the 2023--2026
evidence pass. It does not register a data candidate, authorize a download, or
clear a licence. A future pilot decision must complete the required fields in
[`DATA_AVAILABILITY.md`](../DATA_AVAILABILITY.md), preserve the source
manifest, and assign exactly one role for each evaluated result.

| Product/version | Publisher and official record | Coverage and update state | Possible role — unassigned | Access/provenance decision needed |
|---|---|---|---|---|
| Passive Microwave Hail Climatology V1 (`10.5067/MODEL/DATA101`) | NASA MSFC/GHRC [catalogue](https://data.nasa.gov/dataset/passive-microwave-hail-climatology-data-products-v1-95480) | Near-global 89°S--89°N annual severe-hail occurrence climatology; 1998-01-01 to 2025-03-31; mission-specific periods | Comparison/stratification only, not event labels or diameter truth | Preserve collection/file version, GHRC/Earthdata terms, mission sampling, retrieval date and checksum; resolve target alignment and regional split ([card](../research_corpus/hail/2026_nasa_passive-microwave-hail-climatology.md)) |
| CEMS GFM v4.0 | CEMS [technical documentation](https://global-flood.emergency.copernicus.eu/technical-information/glofas-gfm/) | Sentinel-1-derived global flood extent archive from 2015; near-real-time, 20 m sampling except polar areas; product revisions possible | Fixed-case extent validation or diagnostic only | Preserve API/asset metadata, current terms, Sentinel-1 lineage, acquisition/reference times, likelihood/masks, and version; decide event cause and independent split ([card](../research_corpus/flood/2024_copernicus_global-flood-monitoring.md)) |
| VIIRS VNP64A1 v002 | NASA LP DAAC [collection](https://doi.org/10.5067/VIIRS/VNP64A1.002) | Global monthly 500 m burned-area observations from 2012 onward; documented availability lag | Cross-sensor burned-area sensitivity/benchmark only | Freeze collection/granules/quality flags; audit Earthdata terms, monthly lag, MCD64A1 algorithmic dependence, and event split ([card](../research_corpus/wildfire/2024_giglio_viirs-vnp64a1-v002-burned-area.md)) |
| ERA5-Drought monthly indices | ECMWF [dataset](https://doi.org/10.24381/9bea5e16) | Global monthly ERA5 SPI/SPEI, 1940 to near present; 10 ensemble realizations plus central output; consolidated/intermediate updates differ | Versioned external benchmark or uncertainty sensitivity member | Pin CDS terms, major/minor version, retrieval/as-of state, reference period, and ensemble member; map dependence on ERA5/ERA5-Land/GDO before role assignment ([card](../research_corpus/drought/2026_ecmwf_era5-drought-ensemble-indices.md)) |
| GTSM-ERA5-E v2 | [Zenodo dataset](https://doi.org/10.5281/zenodo.14671593); [CDS record](https://doi.org/10.24381/cds.a6d42d60) | Global tide/surge/annual-mean-sea-level series, 1950--2024; 10-minute, hourly mean, and daily maximum releases | Physical historical benchmark or sensitivity comparator only | Resolve absent displayed Zenodo licence and CDS terms; pin release/forcing/datum/vertical conventions; prove station/event independence before validation ([card](../research_corpus/coastal/2025_aleksandrova_gtsm-era5-e.md)) |

## Cross-product controls

- A public landing page does not establish permitted reuse, redistribution, or
  API stability. Record the accepted terms and attribution in the eventual
  pilot manifest without committing credentials or terms acceptance.
- Pin an identifier, release/collection, retrieval timestamp, checksum or
  immutable asset reference, coverage query, and processing options before a
  result is reproducible.
- Product roles must remain separate. In particular, the satellite or
  reanalysis lineage used to construct a target cannot be hidden when claiming
  independent validation.
- Do not retrieve or materialize dense global products as a consequence of
  this audit. Any approved event output remains sparse `(rows, cols, vals)`.

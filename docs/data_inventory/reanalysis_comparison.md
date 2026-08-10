# Global reanalysis and specialist-source comparison

Status: audited research leads; GF2 governance accepted by [Decision 0008](../decisions/0008-gf2-global-source-role-governance.md); terms and source-role decisions pending
Audit date: 2026-08-10
Governance authority: GF2, accepted by Decision 0008; no source or retrieval authorized

## Role and lineage matrix

| Family | Candidate role | Coverage/support | Access and provenance caveats | Validation/independence boundary |
|---|---|---|---|---|
| ERA5 hourly single levels | Common physical-context candidate | Global, 1940 onward; hourly, native atmospheric support about 31 km | CDS account/terms; final data and ERA5T have different vintages; pin exact request, `product_type`, `expver` where applicable, finalization/as-of state, checksum, and terms review | Reanalysis is not local peril truth or independent validation for any model/context analysis it informs |
| ERA5-Land | Land-surface specialist candidate | Global land, 1950 onward; hourly, 0.1-degree delivery | Final ERA5-forced offline land replay; audit product/version/request/terms, parent ERA5 vintage, and preserve land-only support | It is structurally dependent on ERA5 and cannot validate an ERA5-driven result |
| MERRA-2 | Structural sensitivity candidate | Global, 1980 onward; hourly two-dimensional and three-hourly three-dimensional products | Earthdata product-specific access/terms, version, collection, precipitation and observing-system behavior need audit | Different reanalysis is sensitivity evidence, not independent truth; model/observation lineage still matters |
| JRA-3Q | Long-record sensitivity candidate | Global, 1947 onward; approximately 40 km native model support | Official access/distribution and intended-use terms must be resolved; an NCAR distribution displays CC BY-NC-SA 4.0 | Do not promote under public/open policy until terms are compatible; retain published quality caveats |
| NOAA OISST v2.1 | SST observational-anchor candidate | Global, daily 0.25 degree from 1981 | Blended analysis, preliminary/final update behavior, input lineage, request/terms policy require audit | A separate source family, but not automatically independent of any analysis using shared observations |
| GPM IMERG Final V07 / V08 transition | Precipitation observation candidate | Global, release-specific support/cadence from 1998 | V07 Final ends in September 2025; re-audit the current V08 release state, exact run, request, and terms before a proposal | Cannot be presumed independent of ERA5/MERRA-2 context; audit shared water-vapor and gauge lineage |
| ESA CCI Soil Moisture | Long-record diagnostic candidate | Global daily combined record through the product-specific current cutoff | Current product terms state scientific-use-only; intended project/reuse compatibility remains unresolved, so retain the exact product page, terms artifact, and review date | Diagnostic only until terms and product lineage allow a role |
| NASA SMAP soil moisture | Recent satellite diagnostic candidate | Global daily surface soil moisture from 2015 | Earthdata access, collection/version, quality flags, and record-period limits require audit | Complementary check, not interchangeable with land reanalysis or long-record product |

## Product identity and official records

| Family | Official record and citation anchor | Terms/access check |
|---|---|---|
| ERA5 | [CDS ERA5 single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview); dataset DOI [10.24381/cds.adbb2d47](https://doi.org/10.24381/cds.adbb2d47); [Hersbach et al. (2020)](https://doi.org/10.1002/qj.3803) | CDS account and current terms; CC BY displayed |
| ERA5-Land | [CDS ERA5-Land](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land?tab=overview); [Muñoz-Sabater et al. (2021)](https://doi.org/10.5194/essd-13-4349-2021) | CDS account and current terms; CC BY displayed |
| MERRA-2 | [NASA GMAO MERRA-2 system characteristics](https://gmao.gsfc.nasa.gov/gmao-products/merra-2/system-characteristics_merra-2/); [Gelaro et al. (2017)](https://doi.org/10.1175/JCLI-D-16-0758.1) | NASA Earthdata/collection terms and exact collection version |
| JRA-3Q | [JMA JRA-3Q project](https://www.data.jma.go.jp/jra/html/JRA-3Q/index_en.html); [Kosaka et al. (2024)](https://doi.org/10.2151/jmsj.2024-004) | Exact distributor and intended-use review; NCAR GDEX lists CC BY-NC-SA 4.0 |
| NOAA OISST v2.1 | [NOAA OISST product record](https://www.ncei.noaa.gov/products/optimum-interpolation-sst) | Exact version/update and access terms |
| GPM IMERG Final V07 / V08 transition | [NASA IMERG product information](https://gpm.nasa.gov/data/imerg); [V08 transition notice](https://gpm.nasa.gov/data/news/imerg-v08-transition-schedule); [transition evidence card](../research_corpus/shared/2026_nasa_imerg-v08-transition.md) | Exact run/version, Earthdata access, version-transition policy, and lineage review |
| ESA CCI Soil Moisture | [ESA CCI Soil Moisture product record](https://climate.esa.int/en/catalogue/d4e66299f5054129b8076fb7502949e1/); [terms](https://climate.esa.int/en/projects/soil-moisture/data/terms-and-conditions/) | Scientific-use-only terms; intended project/reuse compatibility unresolved |
| NASA SMAP soil moisture | [NSIDC SPL3SMP Version 9](https://nsidc.org/data/spl3smp/versions/9) | Earthdata/NSIDC collection terms and exact quality policy |

## Required controls before any authorized use

No row above is an accepted source. A future data-bearing GF4-DP proposal must
identify these fields for its exact controlled study; a GF5-linked D4 package
must do the same for its named peril role: exact product/collection/run/version, role, official
citation/link, access and reuse conclusion, native support,
final/preliminary/as-of policy, variable/quality selection, versioned
source-dependency graph, pairwise-independence verdict, request payload,
checksum, retrieval timestamp, transformation, retention location, and
validation boundary. Decision 0009 permits only preparation of the
[proposed/unaccepted GF4-DP-01 H01 review package](../GF4_DP_01_REVIEW_PACKAGE.md);
it does not select any row, settle terms, or permit retrieval or analysis.

Known dependencies requiring explicit treatment include:

    ERA5 -> ERA5-Land
    ERA5 -> GloFAS reanalysis
    ERA5 -> GTSM-ERA5-E
    ERA5 -> CHIRPS v3 daily-rnl
    MERRA-2 + GPCC + ERA5-linked retrievals -> IMERG Final V07
    IMERG Late V07 -> CHIRPS v3 daily-sat

The arrows are provenance warnings, not a complete lineage analysis. They
preclude an automatic independence claim.

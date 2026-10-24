# Global reanalysis and specialist-source comparison

Status: audited research leads; GF2 governance accepted by [Decision 0008](../decisions/0008-gf2-global-source-role-governance.md); [Decision 0010](../decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the H01 research design under a hard pre-execution hold, but no source/product is globally selected or accepted
Audit date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](../GF4_DP_01_EXECUTION_MANIFEST.md).
Governance authority: GF2, accepted by Decision 0008; no source or retrieval authorized

## Role and lineage matrix

| Family | Candidate role | Coverage/support | Access and provenance caveats | Validation/independence boundary |
|---|---|---|---|---|
| ERA5 hourly single levels | Common physical-context candidate; not the H01 collection | Global, 1940 onward; hourly, native atmospheric support about 31 km | CDS account/terms; final data and ERA5T have different vintages; pin exact request, `product_type`, `expver` where applicable, finalization/as-of state, checksum, and terms review | Reanalysis is not local peril truth or independent validation for any model/context analysis it informs |
| ERA5 monthly pressure levels `reanalysis-era5-pressure-levels-monthly-means` | H01-only candidate monthly 200–850-hPa wind-difference reference context path | Global monthly pressure-level fields; H01 period/design bounds are separate from product coverage | Candidate role only; owner-approved H01 execution manifest must fix terms, account/access, final/ERA5T and `expver` rule, request, checksum, and retention before retrieval | Not local wind truth, independent validation, a production backbone, or a globally selected source |
| ERA5-Land | Land-surface specialist candidate | Global land, 1950 onward; hourly, 0.1-degree delivery | Final ERA5-forced offline land replay; audit product/version/request/terms, parent ERA5 vintage, and preserve land-only support | It is structurally dependent on ERA5 and cannot validate an ERA5-driven result |
| MERRA-2 `M2IMNPASM_5.12.4` | H01-only candidate monthly 200–850-hPa wind-difference structural-sensitivity path | Global monthly pressure-level collection; H01 period/design bounds are separate from product coverage | Candidate role only; Earthdata collection terms, account/access, exact request, reprocessing policy, checksum, and retention remain for the owner-approved H01 execution manifest | Structural sensitivity only; not independent truth/validation or a globally selected source |
| JRA-3Q | Long-record sensitivity candidate | Global, 1947 onward; approximately 40 km native model support | Official access/distribution and intended-use terms must be resolved; an NCAR distribution displays CC BY-NC-SA 4.0 | Do not promote under public/open policy until terms are compatible; retain published quality caveats |
| NOAA OISST v2.1 | H01-only candidate monthly SST-anomaly context/diagnostic | Global, daily 0.25 degree from 1981 | Candidate role only; CDR terms, production-era/update behavior, access, exact request, checksum, and retention remain for the owner-approved H01 execution manifest | Not SST truth, a TC target, independent validation, or a globally selected source |
| GPM IMERG Final V07 / V08 transition | Precipitation observation candidate | Global, release-specific support/cadence from 1998 | V07 Final ends in September 2025; re-audit the current V08 release state, exact run, request, and terms before a proposal | Cannot be presumed independent of ERA5/MERRA-2 context; audit shared water-vapor and gauge lineage |
| ESA CCI Soil Moisture | Long-record diagnostic candidate | Global daily combined record through the product-specific current cutoff | Current product terms state scientific-use-only; intended project/reuse compatibility remains unresolved, so retain the exact product page, terms artifact, and review date | Diagnostic only until terms and product lineage allow a role |
| NASA SMAP soil moisture | Recent satellite diagnostic candidate | Global daily surface soil moisture from 2015 | Earthdata access, collection/version, quality flags, and record-period limits require audit | Complementary check, not interchangeable with land reanalysis or long-record product |

## Product identity and official records

| Family | Official record and citation anchor | Terms/access check |
|---|---|---|
| ERA5 hourly single levels | [CDS ERA5 single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview); dataset DOI [10.24381/cds.adbb2d47](https://doi.org/10.24381/cds.adbb2d47); [Hersbach et al. (2020)](https://doi.org/10.1002/qj.3803) | CDS account and current terms; CC BY displayed |
| ERA5 monthly pressure levels (H01 only) | [CDS ERA5 monthly pressure levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means); dataset DOI [10.24381/cds.6860a573](https://doi.org/10.24381/cds.6860a573) | Owner-approved H01 execution manifest required before terms/access acceptance or request |
| ERA5-Land | [CDS ERA5-Land](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land?tab=overview); [Muñoz-Sabater et al. (2021)](https://doi.org/10.5194/essd-13-4349-2021) | CDS account and current terms; CC BY displayed |
| MERRA-2 `M2IMNPASM_5.12.4` (H01 only) | [NASA GES DISC collection](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary); dataset DOI [10.5067/2E096JV59PK7](https://doi.org/10.5067/2E096JV59PK7); [Gelaro et al. (2017)](https://doi.org/10.1175/JCLI-D-16-0758.1) | Owner-approved H01 execution manifest required before Earthdata terms/access or request |
| JRA-3Q | [JMA JRA-3Q project](https://www.data.jma.go.jp/jra/html/JRA-3Q/index_en.html); [Kosaka et al. (2024)](https://doi.org/10.2151/jmsj.2024-004) | Exact distributor and intended-use review; NCAR GDEX lists CC BY-NC-SA 4.0 |
| NOAA OISST v2.1 (H01 only) | [NOAA OISST product record](https://www.ncei.noaa.gov/products/optimum-interpolation-sst); dataset DOI [10.25921/RE9P-PT57](https://doi.org/10.25921/RE9P-PT57) | Owner-approved H01 execution manifest required before CDR terms/access or request |
| GPM IMERG Final V07 / V08 transition | [NASA IMERG product information](https://gpm.nasa.gov/data/imerg); [V08 transition notice](https://gpm.nasa.gov/data/news/imerg-v08-transition-schedule); [transition evidence card](../research_corpus/shared/2026_nasa_imerg-v08-transition.md) | Exact run/version, Earthdata access, version-transition policy, and lineage review |
| ESA CCI Soil Moisture | [ESA CCI Soil Moisture product record](https://climate.esa.int/en/catalogue/d4e66299f5054129b8076fb7502949e1/); [terms](https://climate.esa.int/en/projects/soil-moisture/data/terms-and-conditions/) | Scientific-use-only terms; intended project/reuse compatibility unresolved |
| NASA SMAP soil moisture | [NSIDC SPL3SMP Version 9](https://nsidc.org/data/spl3smp/versions/9) | Earthdata/NSIDC collection terms and exact quality policy |

## Required controls before any authorized use

No row above is an accepted source. [Decision 0010](../decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts the H01 research
design but leaves its three named candidates unselected and execution-held.
Before H01 retrieval, the owner must approve the
[H01 execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md) (manifest accepted 2026-10-04; Stage D held), which must name
the exact product/collection/run/version, role, official citation/link, access
and reuse conclusion, native support, final/preliminary/as-of policy,
variable/quality selection, versioned source-dependency graph,
pairwise-independence verdict, request payload, checksum, retrieval timestamp,
transformation, retention location, and validation boundary. A GF5-linked D4
package must independently do the same for any named peril role. The H01 design
does not settle terms, permit retrieval or analysis, produce results, or make a
source/product globally selected or accepted.

Known dependencies requiring explicit treatment include:

    ERA5 -> ERA5-Land
    ERA5 -> GloFAS reanalysis
    ERA5 -> GTSM-ERA5-E
    ERA5 -> CHIRPS v3 daily-rnl
    MERRA-2 + GPCC + ERA5-linked retrievals -> IMERG Final V07
    IMERG Late V07 -> CHIRPS v3 daily-sat

The arrows are provenance warnings, not a complete lineage analysis. They
preclude an automatic independence claim.

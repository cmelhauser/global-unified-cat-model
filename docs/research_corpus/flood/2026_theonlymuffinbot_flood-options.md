# Flood evidence synthesis: riverine and pluvial candidate options

**Record type:** decision-relevant synthesis (evidence only; no method is adopted)
**Prepared by:** theonlymuffinbot
**Prepared:** 2026-08-09
**Peril:** flood — riverine and pluvial pathways considered separately
**GUCM-H decision supported:** proposed `FLOOD-01` — approve the initial flood hazard definition, candidate data roles, calibration/validation separation, and baseline comparison plan before a flood stage is designed. This record does **not** authorize an implementation or select a method.

## Scope and candidate peril boundary

Riverine flood (channel discharge and floodplain response) and pluvial flood (local rainfall/runoff accumulation) have different processes, input data, and validation observables. They therefore remain separate candidate pathways. Coastal/tidal inundation stays in the coastal lane; TC-associated rainfall requires an explicit future cross-peril attribution/dependence rule. This card does not assume that a discharge anomaly is a flood-depth or flood-extent estimate.

Any future event catalogue must use sparse `(rows, cols, vals)` representation and must not materialize a dense global event cube.

## Open sources and data roles

| Source | Citation and stable access | Public status, access, and licence caveat | Candidate role | Coverage / limitations |
|---|---|---|---|---|
| GloFAS v4 hydrological reanalysis | European Commission JRC / ECMWF, [GloFAS v4.0 hydrological reanalysis release](https://www.ecmwf.int/en/about/media-centre/news/2022/copernicus-emergency-management-service-releases-glofas-v40); [GloFAS technical/data overview](https://global-flood.emergency.copernicus.eu/react/technical-information/glofas-30day/). | CEMS terms grant free, full, and open access and permit reproduction, distribution, adaptation, and combination, subject to the current [CEMS terms](https://ewds.climate.copernicus.eu/licences/terms-of-use-cems). Registration and terms acceptance may be needed for the data store. Cite CEMS, retain release/version, and heed the no-warranty/change-without-notice caveat. | Candidate riverine baseline input/context and calibration reference; potential event-extraction benchmark. **Not independent validation** if its discharge is used to construct or calibrate the candidate hazard. | Global daily hydrological reanalysis, 0.05 degrees for v4.0, from 1980. It is modelled discharge, not observed inundation or depth; regional bias and routing/static-data assumptions remain material. |
| GPM IMERG Final Run V07 | Huffman, G. J., et al. (2024), *GPM IMERG Final Precipitation L3 Half Hourly 0.1 degree x 0.1 degree V07*, GES DISC. [Collection search record](https://disc.gsfc.nasa.gov/datasets?keywords=GPM_3IMERGHH_07&page=1); data-product DOI:[10.5067/GPM/IMERG/3B-HH/07](https://doi.org/10.5067/GPM/IMERG/3B-HH/07). | Public NASA data access through GES DISC/Earthdata; an Earthdata login is required for download. The dataset record must be checked for the current reuse statement and version before acceptance; do not infer a separate licence from NASA hosting alone. Preserve product run (Final), version, request, and access date. | Candidate precipitation forcing/trigger for pluvial analysis and a comparator for other precipitation inputs. | Global 0.1-degree, half-hourly multi-sensor precipitation; V07 record begins 1998. Satellite retrieval and gauge-adjustment errors, latency/run differences, complex terrain, snow/ice, and sub-grid extremes must be represented. |
| Global Flood Database v1 | Tellman, B., et al. (2021), *Satellite imaging reveals increased proportion of population exposed to floods*, Nature 596, 80–86, doi:[10.1038/s41586-021-03695-w](https://doi.org/10.1038/s41586-021-03695-w); [dataset catalog](https://developers.google.com/earth-engine/datasets/catalog/GLOBAL_FLOOD_DB_MODIS_EVENTS_V1). | The catalog declares **CC BY-NC 4.0**. Google Earth Engine access is free only for research, education, and nonprofit use and requires registration. Therefore it is **not eligible as an unrestricted GUCM-H primary production input** without an owner-approved use/distribution assessment. | Candidate research validation/context source only, if the accepted project-use terms permit it; never a silently embedded production asset. | 913 quality-controlled MODIS-mapped events, 2000–2018, with maximum extent, duration, and cloud-observation fields. Event selection, 250-m MODIS-era detection, cloud gaps, permanent-water handling, and limited causal attribution prevent it from being a complete global truth set. |
| LISFLOOD open-source documentation | European Commission JRC, [Open Source LISFLOOD](https://ec-jrc.github.io/lisflood/) and [model documentation](https://ec-jrc.github.io/lisflood-model/). | Open documentation and source links are available. The precise software licence, version, forcing/static-map rights, and reproducible global setup must be verified before code reuse or method adoption. | Candidate physics-based reference implementation and method evidence, not an approved dependency or data source. | Distributed rainfall-runoff model; global configurations require substantial static data, calibration/regionalization, and compute/provenance controls. |

The links above are openly reachable. Dataset availability, software openness, and permitted reuse are separate questions; the stated licence caveats must be resolved in the controlled data inventory and an accepted decision record.

## Method options retained for later comparison

### Riverine

1. **Discharge-threshold event baseline.** Use a release-pinned GloFAS reanalysis and its documented discharge/threshold concepts to identify candidate river events and fit frequency/severity distributions. It is operationally simple but produces a discharge hazard proxy, not an observed inundation/depth product; it cannot use the same GloFAS-derived fields as independent validation.
2. **Independent rainfall-runoff and routing baseline.** Construct a documented reduced or full physical chain using accepted meteorological forcing, river network, terrain, and parameter controls, with LISFLOOD as a reference family. This provides a physics baseline but requires accepted global static inputs, calibration policy for ungauged basins, and a reproducible compute budget before it is feasible.

### Pluvial

1. **Rainfall-event statistical baseline.** Form precipitation accumulation events from a release-pinned IMERG product (and, if approved, a second forcing/context dataset), then model intensity/frequency conditional on season and geographic/catchment strata. This represents rainfall hazard; it must not be labelled flood extent or depth without a separately tested response model.
2. **Rainfall-to-surface-response baseline.** Couple high-temporal-resolution precipitation to accepted terrain, drainage, soil, and land-cover descriptors to infer a sparse surface-response indicator. This needs an explicit resolution claim, drainage/urban-data licence review, and independent observed-flood validation; no such global response formulation is selected here.

No ML method is selected. Any future ML candidate remains downstream of a physics/statistics baseline and must include out-of-sample validation, tolerance, OOD detection, and a fallback.

## Validation design implications

- Establish disjoint calibration, model-selection, and final test event/time blocks. Do not use GloFAS-derived quantities to both define/calibrate an event and claim independent validation of that same quantity.
- For riverine candidates, seek an open observation-based discharge and/or inundation validation source with documented station/event provenance. This card identifies none as accepted; cross-border gauge availability and reuse rights are a current gap.
- If permitted after licence review, the Global Flood Database can assess event extent and timing for a subset: report extent overlap/precision/recall and timing errors alongside `clear_views`, cloud fraction, permanent-water mask, event-selection, region, and flood-cause strata. Do not score missing MODIS observations as dry truth.
- For pluvial candidates, separate the correctness of rainfall extremes from the correctness of inundation response. Validate each assertion at its own observable and resolution; use spatial and temporal block holdouts to avoid neighboring-pixel/event leakage.
- Define the hazard intensity variable and acceptance tolerances before tuning. A validation plan must state whether it evaluates discharge, rainfall accumulation, binary extent, duration, depth, or another variable.

## Assumptions, uncertainty, and known limitations

- Flood hazard is process- and scale-dependent. Channel discharge, local runoff, flood extent, duration, and depth are not interchangeable and have different observational error models.
- GloFAS represents a modelling chain with calibration/regionalization and static-data assumptions; its historical fields are valuable benchmarks but can share error with a method derived from the same system.
- IMERG's satellite retrieval and gauge-adjustment process does not resolve all convective/sub-grid extremes, particularly where gauges or sensors are sparse. Run/version and accumulation window can change event definition.
- The Global Flood Database is event-selected and remote-sensing limited; it has cloud-observation fields precisely because observability varies. Its CC BY-NC 4.0 licence is a material governance constraint.
- Riverine, pluvial, coastal, and TC-rainfall processes may co-occur. A later shared dependence policy must prevent double counting while retaining physically plausible joint events.

## Decision gates and non-adoption statement

`FLOOD-01` needs the scientific owner to decide:

1. The initial hazard variable(s) and pathway boundary: discharge, rainfall, extent, duration, depth, or a clearly bounded combination; plus riverine, pluvial, coastal, and TC-rainfall attribution.
2. Whether GloFAS v4 is accepted as a primary benchmark/context source, its exact dataset/release/access terms, and the rule preventing circular calibration/validation.
3. Whether IMERG Final V07 is accepted, the exact run/version/cadence and Earthdata access/provenance policy, and any approved companion forcing.
4. Whether the CC BY-NC 4.0 Global Flood Database can be used for the project's intended validation purpose; if not, the owner must select an alternative open validation source.
5. Which riverine and pluvial baseline families are compared first, the test-block design, uncertainty stratification, and predeclared tolerances.

Until an accepted decision record resolves these gates, this material is research evidence only and must not be translated into flood production code.

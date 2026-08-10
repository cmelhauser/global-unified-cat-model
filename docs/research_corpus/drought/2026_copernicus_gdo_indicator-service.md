# Copernicus Global Drought Observatory indicator service

## Citation and access

European Commission, Joint Research Centre, Copernicus Emergency Management
Service (CEMS), 2026. *Global Drought Observatory (GDO): WMS service and
indicator downloads*. Service documentation:
<https://drought.emergency.copernicus.eu/data/wms-service>; data downloads:
<https://drought.emergency.copernicus.eu/tumbo/gdo/download/>; indicator
directory: <https://drought.emergency.copernicus.eu/data/Drought_Observatories_datasets/>.

For the multi-indicator design context, see European Commission JRC, 2021.
*Risk of Drought Impacts for Agriculture (RDrI-Agri) indicator factsheet*:
<https://drought.emergency.copernicus.eu/data/factsheets/factsheet_rdri_agri.pdf>.

**Open-access/licence status:** Copernicus describes its information services
as free and open. Confirm terms for each selected service/product and archive
the relevant terms and product metadata at acquisition. The RDrI-Agri risk
product is out of scope as a GUCM-H output because it incorporates exposure and
vulnerability; it is cited only to identify this boundary.

## Scope and evidence

- **Peril/domain:** global drought monitoring and early-warning indicators.
- **Data/service content:** the service exposes, among others, SPI/SPEI,
  soil-moisture anomaly, fAPAR anomaly, terrestrial-water-storage anomaly,
  low-flow, and forecast layers. Availability, coverage, latency, version, and
  download format vary by indicator and must be inspected per product.
- **Inputs:** the published service combines public reanalysis, satellite,
  gauge-based, and modelled information. Some layers are derived products, so
  their upstream observation/reanalysis dependencies must remain visible.

## Candidate public-data roles

- **Method/benchmark evidence:** candidate reference for a transparent
  multi-indicator drought-state taxonomy and for externally published indicator
  labels.
- **Hazard-input candidate:** individual non-risk GDO layers may be evaluated
  as benchmark inputs only after product-level licence, version, coverage, and
  update policy review.
- **Independent validation:** GDO products are not automatically independent of
  any GUCM-H input sourced from ERA5, CHIRPS, satellite vegetation, GRACE, or
  related upstream products. Independence must be assessed layer by layer.
- **Explicit exclusion:** do not use RDrI-Agri or any other exposure/
  vulnerability/impact composite as a hazard target, feature, or output.

## Method options supported (none selected)

1. Benchmark single-indicator drought states against public GDO counterparts.
2. Evaluate a component-preserving multi-indicator drought state using separate
   meteorological, soil-water, vegetation, and hydrological evidence.
3. Use GDO only as an external qualitative/operational comparison and derive
   all GUCM-H baseline features from separately versioned primary products.
4. Reject a layer if its upstream dependencies prevent an independent
   validation design or if its service terms/version history are inadequate for
   reproducibility.

No GDO layer, threshold, composite class, or operational dependency is chosen
by this card.

## Independent-validation implications

- The indicator service may share upstream data with a candidate GUCM-H model;
  it cannot be labelled independent without a dependency map and split.
- A useful external test can withhold years/regions and compare event onset,
  escalation, recovery, and component disagreement rather than just agreement
  with the latest map tile.
- Validate against distinct observation families where possible: e.g.,
  streamflow/storage for hydrological states and vegetation/soil moisture for
  agricultural states, with provenance recorded.

## Assumptions, limitations, and uncertainty

- Service layers are operational products whose definitions and versions may
  change; retrieval date, layer name, version, time stamp, and upstream source
  metadata are essential.
- Composite labels encode threshold and sequencing choices and may not transfer
  across climates or drought categories without evaluation.
- Derived indicators can obscure upstream data gaps and observation dependence.
- The service is evidence for hazard monitoring, not a licence to add risk,
  exposure, vulnerability, or loss modelling to GUCM-H.

## GUCM-H decision supported

**Drought D-04 — decide whether any non-risk GDO indicator is used only as an
external benchmark or may be considered as a candidate derived input, and
document the dependency map, version policy, and independent-validation split.**

## Integration note for the corpus/data integrator

Record each considered GDO layer separately rather than adding “GDO” as one
undifferentiated dataset. Flag RDrI-Agri and all risk composites as excluded by
the hazard-only policy.

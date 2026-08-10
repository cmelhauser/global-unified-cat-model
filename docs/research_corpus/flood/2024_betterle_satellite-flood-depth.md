# Terrain-constrained depth inference from satellite inundation evidence

**Record type:** method and validation evidence; not a method adoption
**Peril:** flood (event water-surface/depth inference conditional on an
observed inundation map)
**GUCM-H decision supported:** `FLOOD-01` candidate post-processing baseline
family and depth-claim validation gate.

## Citation and access

Betterle, A. and Salamon, P. (2024), “Water depth estimate and flood extent
enhancement for satellite-based inundation maps,” *Natural Hazards and Earth
System Sciences*, 24, 2817–2836,
[https://doi.org/10.5194/nhess-24-2817-2024](https://doi.org/10.5194/nhess-24-2817-2024).
The peer-reviewed article is open under CC BY 4.0. The authors report an
openly available Python implementation of their FLEXTH procedure; its exact
software version/licence and all separately sourced DEM, flood-map, and mask
terms must be checked before any reuse. The article is method evidence, not a
licence grant for its input data or a global operational configuration.

## What is new versus existing flood evidence

The existing flood evidence correctly separates remotely observed extent from
depth. This 2024 study adds a recent, non-ML baseline candidate that explicitly
uses wet--dry boundaries and topography to infer water level/depth and expand
an observed extent into satellite no-data areas. It does **not** validate or
approve a global depth product, and it does not replace the need for an
independent depth/water-level reference.

## Method evidence and candidate role

FLEXTH is an unsupervised, terrain-constrained procedure: given an inundation
map, a digital terrain model (DTM), and optional water/no-data masks, it uses
terrain elevation at wet--dry boundaries to estimate water levels/depths in
connected flooded regions and to enhance extents in excluded regions. The
authors describe it as scalable over large areas, and demonstrate a benchmark
route using ICESat-2 altimetry where timing permits.

Retained **UNSELECTED** options are:

1. Compare a transparent boundary-and-DTM inference baseline with a
   separately approved hydrologic/hydrodynamic response baseline, only after a
   flood-extent observation source and vertical-datum policy are accepted.
2. Use it solely as an event-specific diagnostic for a fixed validation set;
   do not treat inferred depth as observed truth.
3. Reject depth inference at global scale if input resolution, vertical datum,
   connectivity, or independent validation cannot support its physical claim.

This procedure is conditional on an observed flood mask. It is not a method
for generating flood hazard directly from rainfall/discharge and cannot assign
riverine, pluvial, or coastal causation.

## Validation and uncertainty implications

- Validate the three propositions separately: input extent, inferred water
  level/depth, and no-data-area extension. Extent agreement alone cannot prove
  depth skill.
- Use temporally matched, independently held-out water-level/depth evidence;
  ICESat-2's revisit geometry and timing constrain its utility and must be
  documented, not filled in as absence of error.
- Predeclare spatial/event holdouts and report errors by terrain slope,
  flood-connected component size, land cover, urban/rural status, DTM quality,
  wet--dry-boundary density, input-map likelihood, and flood process.
- Preserve and propagate uncertainty from flood detection, DTM elevation,
  vertical datum, water-surface non-planarity, hydraulic barriers/connectivity,
  vegetation/buildings, and observation time relative to the peak.

## Limitations and decision gate

The physical simplification is most vulnerable where a connected-component
water surface is not well represented by boundary elevations: steep terrain,
urban drainage, levees/barriers, bridges, narrow channels, vegetation, and
rapidly changing flows. Satellite inundation maps have blind spots, while
global DTMs have location-dependent vertical and surface biases. The original
paper's case evidence cannot serve as independent GUCM-H validation.

`FLOOD-01` must first define a depth or water-level target, accepted extent and
terrain sources, a common vertical datum, process boundary, and an independent
benchmark. All methods and data roles in this card remain **UNSELECTED** until
that decision is accepted.

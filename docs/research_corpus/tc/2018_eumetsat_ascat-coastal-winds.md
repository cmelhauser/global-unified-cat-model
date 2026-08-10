# MetOp-A ASCAT coastal wind record for TC sensitivity checks

**Record type:** source evidence; not a data-role adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` direct-sensor open-ocean sensitivity
reference and lineage-control requirement.

## Citation and access

The official PO.DAAC record identifies **MetOp-A ASCAT Level 2 12.5-km Ocean
Surface Wind Vector Climate Data Record Optimized for Coastal Ocean, Version
1.0**, short name `ASCATA_L2_COASTAL_CDR`, DOI
[10.15770/EUM_SAF_OSI_0007](https://doi.org/10.15770/EUM_SAF_OSI_0007), at the
[product record](https://podaac.jpl.nasa.gov/dataset/ASCATA_L2_coastal_CDR).
The provider's requested citation is EUMETSAT/OSI SAF (2018), version 1.0;
the record also links the validation report and user guide.

The product record says use is granted free of charge with an EUMETSAT
copyright credit, while data objects require Earthdata Login. Preserve exact
provider credit, data-access/terms date, collection concept ID, and product
revision before any use. No credentials acceptance or retrieval is authorized
by this card.

## Data role and relevance

This completed record covers 2007-01-01 through 2014-04-01, global ocean, as
12.5-km satellite-native swaths of 10-m ocean wind vectors. It discards
non-sea retrievals and retrieves winds near, but not over, coasts. It is a
direct-sensor-derived reference with irregular swath/time sampling rather than
a continuous TC field.

Its possible role is **diagnostic/sensitivity evidence** for a support-aligned
open-ocean TC pilot. It cannot validate land winds, complete event footprints,
gusts, unsampled inner cores, or a global all-surface claim. It must not be
used to fit a baseline and then be presented as independent validation.

## Lineage, validation, and limits

- NBS v2.0 lists ASCAT among its satellite input families. Therefore ASCAT is
  **not automatically independent** of an NBS-based primary validation result;
  it is diagnostic unless a product/version/time-specific lineage audit proves
  non-overlap.
- Before any evaluation, lock native wind convention, quality flags, rain/ice/
  land screening, pass-time collocation, vector-to-speed treatment, and spatial
  aggregation. The 2007--2014 observation period is separate from later
  satellite-era validation and must be reported as such.
- Report coverage/abstention, basin, coastal distance, latitude, intensity,
  rain/quality flag, and sampling geometry. Satellite retrieval limits and
  storm rain/very-high-wind conditions are observation uncertainty, not missing
  values to fill from a model or best track.

## Non-adoption gate

`TC-01` must determine terms/access, selected collection/quality policy,
lineage overlap, role, support alignment, split, and explicit diagnostic-only
or independent verdict. It remains an **audited lead / terms pending**.

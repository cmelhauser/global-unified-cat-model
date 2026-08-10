# CYGNSS Level 2 ocean-surface winds for TC footprint validation

**Record type:** source evidence; not a data-role adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` candidate independent open-ocean
wind-footprint validation route and its support limitations.

## Citation and access

NASA PO.DAAC lists **CYGNSS Level 2 Science Data Record Version 3.2**,
collection `CYGNSS_L2_V3.2`, DOI
[10.5067/CYGNS-L2X32](https://doi.org/10.5067/CYGNS-L2X32), at the
[official product record](https://podaac.jpl.nasa.gov/dataset/CYGNSS_L2_V3.2).
The product record identifies a 2024-03-05 release and lists the Level-2 wind
speed retrieval algorithm document. Its displayed citation text calls the
dataset “Version 3.1” despite the V3.2 collection/DOI; a future manifest must
preserve the provider record, collection concept ID, and access date and resolve
that metadata discrepancy rather than silently correcting it.

The collection is active and Earthdata Login protects the data objects. It is a
public NASA science collection, but account/terms acceptance, exact access
route, applicable attribution, collection revision, and file checksums remain
unreviewed for GUCM-H. No credentials acceptance, download, cache, or
derivative artifact is authorized by this card.

## Data role and relevance

CYGNSS V3.2 supplies time-tagged, geolocated **average ocean wind speed** at
25 km by 25 km nominal resolution from 2018-08-01 onward. Its constellation is
designed to sample ocean surface winds in tropical cyclones, but observations
are satellite-native samples rather than a continuous, storm-wide wind field.
The product's coverage is approximately 40°S--40°N, global in longitude, with
hourly-to-subdaily sampling.

It is a **proposed independent-validation candidate only** for the oceanic
portion of a historical TC wind-footprint pilot. The proposed comparison would
collocate a pre-specified, 25-km / pass-time aggregation of a modelled wind
field with quality-controlled CYGNSS samples from final held-out storms.
CYGNSS must not calibrate the parametric wind profile, radius relation, or
model-selection choices if it is used for that final claim.

## Lineage, validation, and uncertainty

- Independence is provisional, not assumed. Before any proposal becomes
  accepted, review the published Level-2 algorithm and provenance to show that
  the selected retrieval and its ancillary inputs do not consume the same
  IBTrACS values, parametric footprint, or fitted events used by the baseline.
- Keep entire storms out of all size/profile fitting and use a final time/basin
  block within the V3.2 record. Match support, time tolerance, quality flags,
  rain/land/ice exclusions, and the satellite's sampling geometry before
  calculating any score.
- CYGNSS cannot validate land winds, gusts, a full global field, storm sections
  outside its latitude band, or unsampled portions of a storm. It also cannot
  by itself establish an exact 1-minute wind convention or inner-core peak.
  Those limits restrict the validation claim rather than being filled with
  ERA5 or best-track values.
- Report coverage/abstention, storm intensity, basin, observation density,
  latitude, and wind-speed-tail strata. Treat product version/reprocessing,
  retrieval uncertainty, collocation, and support mismatch as named UQ terms.

## Non-adoption gate

`TC-01` must approve the exact collection/version, terms/access determination,
quality and collocation policy, lineage verdict, final holdout, support-aligned
metrics/tolerance, and the no-claim boundary outside sampled open ocean. Until
then CYGNSS is an **audited lead / terms pending**, not an accepted source or
retrieval authorization.

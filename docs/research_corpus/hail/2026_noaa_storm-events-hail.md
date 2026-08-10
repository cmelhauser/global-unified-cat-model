# NOAA Storm Events Database — hail reports

## Bibliographic and access record

NOAA National Centers for Environmental Information (accessed 2026-08-09),
*Storm Events Database*. [https://www.ncei.noaa.gov/stormevents/details.jsp?type=eventtype](https://www.ncei.noaa.gov/stormevents/details.jsp?type=eventtype).
The official page links to search, bulk CSV downloads, documentation, collection
sources, and event-type definitions. It states that the database contains
NWS-entered records from 1950 onward, with collection/processing changes and
event-type-specific periods of record.

The public download route is visible on the official page. A data-inventory
record must still capture the specific bulk-file URL, retrieval date, terms,
versioning behavior, and any redistribution restriction before use.

## Scope and evidence

- **Peril/domain:** U.S. hail reports; event attributes and periods of record
  vary across the database history.
- **Data inputs:** reports entered by the National Weather Service; these are
  public government data but are report-based observations rather than uniform
  spatial sampling.
- **Candidate role:** supplementary U.S. historical occurrence/size evidence or
  a held-out report-based diagnostic. Not a global primary input and not a
  stand-alone truth set.

## Candidate roles and method options — not selected

- Compare report-conditioned frequency/severity diagnostics with a radar-based
  product over a predeclared common period.
- Use only quality-screened, documented hail records to assess whether modeled
  threshold exceedance has plausible seasonal and regional behavior.
- Treat report size as a separately typed observation rather than coercing it to
  a radar-derived MESH value or a continuous physical truth.

## Validation implications

- A report set used for training cannot also be called independent validation;
  use non-overlapping years, regions, or another observation family.
- Score reporting-aware summaries (for example, aggregation to season/region)
  alongside event matching, and disclose report-density/population sensitivity.
- Harmonize only documented eras and definitions. The page explicitly warns of
  changing collection/processing procedures and unique periods of record.

## Assumptions, uncertainty, and limitations

- Public reports can omit events, have location/time/size uncertainty, and vary
  with observers and reporting practice. The record is unsuitable for asserting
  uniform spatial detection probability.
- Historic availability does not eliminate revisions or definition changes.
- This source provides no global validation coverage.

## GUCM-H decision supported

Supports a future **U.S. report-data eligibility and validation-role decision**:
define permitted periods, quality filters, non-overlap rules, and the statement
of reporting bias required in any evaluation. No calibration use is approved.

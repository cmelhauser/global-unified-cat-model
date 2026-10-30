# Research corpus

Store bibliographic records, open-access links, and method cards here during
Phase 1. This directory is evidence, not a source-code staging area: a peril
method may be proposed only after its supporting record is present.

## Layout

```text
research_corpus/
|-- shared/       # multi-peril architecture, dependence, uncertainty
|-- tc/           # tropical cyclone
|-- hail/         # severe convection and hail
|-- flood/        # riverine and pluvial flood
|-- wildfire/
|-- drought/
|-- coastal/      # coastal inundation and sea-level context
`-- governance/   # ML governance, reproducibility, validation practice
```

Use one Markdown file per source or decision-relevant synthesis. File names use
`YYYY_first-author_short-title.md`; do not commit copyrighted PDFs unless their
licence explicitly permits redistribution.

## Required record fields

Every record must state:

- Full citation, stable URL/DOI, and open-access/licence status.
- Peril(s), spatial/temporal domain, data inputs, and whether each input is public.
- Proposed use: method, hazard input, calibration, or independent validation.
- Assumptions, known limitations, uncertainty treatment, and validation evidence.
- The GUCM-H decision it supports, or why it was not adopted.

A full card carries every field above as its own statement. A compact
second-pass card (a short evidence record) may fold the peril/domain,
data-input, and proposed-use statements into its Citation and access,
Relevance, Method, Limitations, and Decision sections rather than giving each a
separate line, provided those sections together still say which perils and
inputs are involved, whether each is public, and the proposed use.

Compact cards carry their date in the citation (the year in the file name),
not necessarily an access or checked date. The product and terms cards
(`tc/2022_saha`, `coastal/2016_muis`, `coastal/2023_haigh`,
`coastal/2026_copernicus_ems`, `drought/2015_funk`,
`drought/2026_copernicus_gdo`, `flood/2021_tellman`,
`wildfire/2018_giglio_modis`, `wildfire/2024_giglio_viirs`) must be re-checked,
with an access date added, before any decision relies on them.

Update `docs/literature_review.md` with the source's one-line synthesis and
`docs/DATA_AVAILABILITY.md` whenever it introduces a primary-data **research
lead**. Follow the data-admission state machine there; an evidence candidate is
not automatically a proposed or accepted data candidate.

## Canonical decision traceability

A corpus card may retain a legacy decision identifier for evidence
traceability, but that identifier is evidence shorthand only. The canonical
all-peril mapping and boundary are in
[PERIL_DEPENDENCY_MAP.md](../PERIL_DEPENDENCY_MAP.md). A future per-peril
implementation requires the accepted GF5 Global Context contract, that peril's
local intent, and compatible D2--D7 decisions; a corpus record makes no data,
method, source-role, or validation selection.

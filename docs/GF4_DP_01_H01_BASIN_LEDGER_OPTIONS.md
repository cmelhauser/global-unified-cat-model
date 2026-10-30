# GF4-DP-01 H01 basin × ocean-mask ledger — owner option set

Status: decision aid. The owner's selection from it, made on 2026-10-01 by
delegation, is recorded in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
section 3, not here. The hard pre-execution hold on H01 is unchanged; no
provider terms, account, credential, request, retrieval, cache, code, analysis,
or result is authorized by this document or by the selection.
Date: 2026-09-20 (selection recorded 2026-10-01)
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Target artifact: [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
section 3 ledger scaffold
Governing controls: [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md)
section 2 and the [regionalization framework](REGIONALIZATION_FRAMEWORK.md)

## Recorded outcome

On 2026-10-01 the owner asked the AI contributor to choose ("Pick the best for
you") and adopted the result as owner choice 3:
- **A1** with a 40° cap and all four marginal seas out;
- a land-path NA/ENP divide;
- **`SEP`** as a named unsupported region;
- the proposed **B** set;
- **C3** with no spread abstention;
- **D1** and **D-e1**;
- design-lock steps 1--7 unchanged with **E-a**.

The `A1` draft geometry below is **not adopted as written**. Checked against
known coastlines, it had four defects, each corrected in the manifest:
- its stepped NA/ENP divide crossed Pacific and Gulf of Mexico water;
- its `NA` east limit left the northern Gulf of Guinea in no basin;
- its `NA` and `MED` boxes overlapped, and the `MED` box took in part of the
  Bay of Biscay;
- its 100°E `NI`/`WNP` meridian put part of the Gulf of Thailand into `NI`.

The selection is an owner determination by delegation. It is not independently
reviewed, and it authorizes nothing. The rest of this document is retained
unchanged as the record of what was considered.

## Purpose and hard boundary

The [owner review package](GF4_DP_01_H01_OWNER_REVIEW.md) records required owner
choice 3, *support/crosswalk authority*, as open and describes it as a
scientific/support decision that an agent may not infer. This document does not
infer it. It converts that open choice into named, comparable options with
their trade-offs, so the decision is a selection between stated alternatives
rather than a blank field.

Nothing here selects a geometry, mask, product, licence, threshold, or value.
Every option below still requires the owner's selection, a provenance/terms
review, and the independent review already required by the manifest. An option
marked *proposed* is the AI contributor's recommendation for the owner to
accept, revise, or reject; it carries no authority until the owner records it
in the manifest.

This document creates no polygon file, mask, grid, schema, fixture, cache, or
code. The draft coordinates in option A1 are text for review, not an asset.

## Open sub-decisions

The manifest ledger scaffold leaves five things unselected. They are separable,
and B–E can be decided independently of A.

| ID | Sub-decision | Manifest ledger field |
|---|---|---|
| A | Basin set identity and boundary authority | Basin identity and role; geometry reference |
| B | Geometry conventions: CRS, antimeridian, area weighting | Geometry reference; weight and denominator rule |
| C | Ocean-mask identity and semantics | Ocean-mask identity and role; membership rule |
| D | Sea-ice and OISST error-field rule | Sea-ice and error rule |
| E | Operator-order confirmation and transform placement | Operator order |

The owner has already recorded the reporting scope: six core basins plus a
separate South Atlantic and Mediterranean, source-native support with no
regridding, imputation, or pooling, a 90% valid fractional-ocean-area
threshold, and a fractional-overlap membership baseline with centroid and
full-cell-containment sensitivities. Those recorded values are inputs here, not
choices to be reopened.

## A. Basin set identity and boundary authority

### A1 — repository-declared WGS84 polygons (proposed)

Define all eight basins inside this repository as an explicit, versioned table
of WGS84 vertices. The ledger's boundary authority is that table and its
digest.

- **For:** no third-party licence, account, or terms review enters the critical
  path; the geometry is immutable, diffable, and reproducible from the
  repository alone; antimeridian handling is fixed by construction; it complies
  directly with the design lock's rule that basin boundaries must not be
  inferred from a source product or TC records.
- **Against:** the boundaries are bespoke rather than an external authority, so
  each dividing line needs a stated rationale and the independent reviewer must
  check them individually.

Draft candidate boxes, capped at 40°N/40°S, for the owner to confirm, revise,
or reject line by line. Every row is a proposal, not a selection.

| Basin ID | Name | Latitude | Longitude | Notes for the owner |
|---|---|---|---|---|
| `NA` | North Atlantic | 0°–40°N | isthmus divide to 0° | East limit 0°; west limit is the stepped divide below, not a meridian |
| `ENP` | Eastern North Pacific | 0°–40°N | 180° to isthmus divide | Shares the stepped divide with `NA` |
| `WNP` | Western North Pacific | 0°–40°N | 100°E–180° | Includes the South China, Yellow, and East China Seas |
| `NI` | North Indian | 0°–30°N | 40°E–100°E | Red Sea and Persian Gulf inclusion is an open sub-choice |
| `SI` | South Indian | 0°–40°S | 20°E–135°E | West limit at the conventional Agulhas divide |
| `SP` | South Pacific | 0°–40°S | 135°E–120°W | Water east of 120°W is excluded or named unsupported |
| `SA` | South Atlantic | 0°–40°S | 68°W–20°E | 68°W is inland everywhere in range, avoiding Pacific slivers |
| `MED` | Mediterranean | 30°–46°N | 6°W–36°E | Exceeds the 40°N cap by design; Black Sea inclusion is an open sub-choice |

A rectangle cannot separate the North Atlantic from the Eastern North Pacific,
because the divide follows the American landmass. Draft stepped divide, west of
which is `ENP` and east of which is `NA`:

```text
(0°N, 78°W) -> (8°N, 78°W) -> (16°N, 95°W) -> (20°N, 97°W) -> (32°N, 97°W)
```

This places the Gulf of Mexico and the Caribbean in `NA` and the Mexican and
Central American Pacific coast in `ENP`. The alternative is a plain 90°W
meridian, accepting that a sliver of Pacific water is reported as Atlantic; that
misassignment would be visible in the coverage diagnostics but not corrected by
them.

Three open sub-choices inside A1, each a yes/no the owner records:

1. Latitude cap at 40° versus 60°. A 40° cap keeps every basin inside the band
   the H01 question is about and makes sea ice nearly irrelevant. A 60° cap
   covers more of the North Atlantic and South Indian but admits seasonal ice
   at the margins, which interacts with D and with the 90% coverage threshold.
2. Marginal seas: Red Sea, Persian Gulf, Black Sea, and Sea of Marmara in or
   out. Each is small, semi-enclosed, and has SST behaviour unlike the open
   basin it adjoins.
3. Water east of 120°W in the South Pacific: excluded, or reported as a named
   unsupported region.

### A2 — an external published marine-region product

Adopt a published polygon product, such as an IHO sea-areas or Natural Earth
marine layer, and aggregate its units into the eight reporting basins.

- **For:** an external, citable authority with its own release identity.
- **Against:** those products are seas, not tropical-cyclone basins, so an
  aggregation rule is still required and is still bespoke; it adds a licence,
  version, and provenance review to the critical path; a product release can
  change under a stable name, which the framework's versioning rule then has to
  absorb.

Choose this only if an external authority is worth more than the added review,
because it does not remove the need for a declared aggregation rule.

### A3 — basin codes from a TC record product — not eligible

Taking boundaries from IBTrACS basin codes or a similar TC record is excluded
by the design lock: *do not infer basin boundaries from a source product or TC
records*. It is listed here so the exclusion is on the record, not so it can be
weighed.

## B. Geometry conventions

| Sub-choice | Options | Proposed |
|---|---|---|
| CRS | EPSG:4326 WGS84 geographic; no projected CRS | EPSG:4326 |
| Longitude range | `[-180, 180)` with explicit polygon splits at the antimeridian, or `[0, 360)` matching most source grids | `[-180, 180)` with splits |
| Cell area | Analytic spherical graticule area, `R² · Δλ · (sin φ₂ − sin φ₁)`, or a `cos(latitude)` approximation | Analytic spherical |
| Sphere radius | Declared constant | 6 371 008.8 m, with the WGS84 ellipsoidal area as a declared sensitivity |
| Poles | Not reachable under a 40° or 60° cap | Record the cap as the reason |

The analytic spherical area is exact for rectilinear cells, needs no geometry
library, and can be recomputed by a reviewer from the formula alone. The
`cos(latitude)` approximation is simpler still but introduces a latitude-
dependent bias in the weights that would have to be reported as its own
sensitivity.

## C. Ocean-mask identity and semantics

The three source paths carry their own validity and land-sea semantics, and
those semantics do not agree cell for cell.

### C1 — per-path native validity only

Each ledger row uses its own source's validity and land-sea semantics; nothing
is harmonized.

- **For:** strictly source-native; no third-party mask, licence, or terms; no
  mask is imposed on a source that already declares validity.
- **Against:** the OISST basin-month water area is not identical to the ERA5 or
  MERRA-2 one, and H01 compares those paths. The difference becomes a silent
  component of any disagreement between them.

### C2 — one external mask for every path

Apply a single external ocean polygon or land-sea mask product to all three
paths.

- **For:** one common denominator, so a path difference is not a mask
  difference.
- **Against:** adds a licence and provenance review; imposes a non-native mask
  over each source's own declared validity; a mask at one resolution applied to
  three different native supports creates marginal-cell rules of its own. The
  framework is explicit that a mask is not an observation.

### C3 — native validity plus a reported cross-path coverage diagnostic (proposed)

Keep C1's per-path native validity as the only thing that decides whether a
value is usable, and add a predeclared diagnostic: for every basin × month,
record each path's valid fractional ocean area and the spread between paths.
The spread is reported alongside every stratum, so a mask-driven difference is
visible rather than absorbed into the result.

- **For:** keeps the source-native rule intact, removes no data, adds no
  third-party dependency, and makes the C1 weakness measurable instead of
  unstated.
- **Against:** it introduces one new pre-registered parameter if the owner also
  wants an abstention rule attached to the spread.

Optional and separable: abstain from a stratum when the between-path spread in
valid fractional ocean area exceeds a declared tolerance. A candidate value is
5 percentage points. This is a new pre-registered number; it must be fixed
before inspection or not adopted at all.

## D. Sea-ice and OISST error-field rule

### Sea ice

| Option | Rule | Trade-off |
|---|---|---|
| D1 (proposed) | Exclude a cell-month if the OISST ice field indicates any ice on any day of that month | No tunable parameter and no route for ice-influenced SST to enter an anomaly; costs coverage at basin margins |
| D2 | Exclude a cell-month when mean ice concentration exceeds a declared fraction, candidate 0.05 or 0.15; flag sub-threshold cells | Retains more coverage; the threshold is an arbitrary pre-registered number the reviewer must accept |
| D3 | Exclude poleward of a fixed latitude only | Season-blind proxy with no direct reference to the ice field; not recommended |

D1 pairs naturally with a 40° latitude cap, where ice is rare and the coverage
cost is small. Under a 60° cap, D1 will likely push North Atlantic and South
Indian winter strata below the 90% coverage threshold. That outcome is an
abstention, recorded as unsupported — it is not a reason to relax the rule
afterwards.

### OISST error field

| Option | Rule | Trade-off |
|---|---|---|
| D-e1 (proposed) | Record the error field per basin-month as a diagnostic; do not weight or filter by it | Keeps the estimand simple and pre-registered; the error information is preserved for interpretation |
| D-e2 | Use it as an inverse-variance weight | Changes the estimand and interacts with the area weights; would need its own justification and sensitivity |
| D-e3 | Use it as a validity filter above a threshold | Adds a second tunable and can silently remove exactly the regions with the weakest observing support |

Production-era treatment is required under every option: the OISST record spans
substantial changes in observing systems, so the era structure must be recorded
and carried into the uncertainty statement rather than assumed stationary.

## E. Operator order and transform placement

**Proposed: adopt design-lock steps 1–7 unchanged.** The order is already
written, reviewable, and preserves source-native support. Adoption is part of
the estimand and cannot be chosen after a result is seen.

The design lock also requires the manifest to state one thing its steps leave
open: whether a seasonal, anomaly, or trend transform is fitted before or after
the basin summary.

| Option | Placement | Trade-off |
|---|---|---|
| E-a (proposed) | Summarize to basin-month first, then fit the transform on the basin-month series | The analysis unit and the transform unit match; far cheaper; the anomaly reference is a single basin-scale series |
| E-b | Fit per native cell, then summarize | Preserves within-basin structure of the anomaly reference; much heavier; the basin summary then mixes cell-specific references |

Either is defensible. E-a matches the stated estimand, which is a basin × season
context question, and keeps the no-dense-array constraint easy to honour.

## What every option still requires

Selecting from this menu does not complete the ledger. Regardless of the
choices, the manifest still needs:

1. the ledger identity, semantic version, date, and SHA-256 digest, assigned
   when the geometry and mask rows are first complete;
2. a provenance and terms review for any external product a choice introduces —
   A2 and C2 add one, A1 and C3 do not;
3. one source-support row per candidate path, with native coordinates, calendar,
   vertical-level pairing, units, missing and quality semantics, and coverage
   period;
4. the 24 minimum ledger rows instantiated with real basin IDs, and any
   additional predeclared crosswalk sensitivity declared before inspection; and
5. the independent reviewer's per-section disposition on the completed ledger.

The statistical lock — required owner choice 4 — is separate and is not
addressed here. It was open when this option set was drafted and was answered
by the owner on 2026-09-22 from the
[pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md); the
recorded values are in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3.
Nothing in that record selects any A--E item here.

## Owner response template

This records a support/crosswalk selection for manifest completion. It is not
an execution decision, and it does not lift the hold.

```text
H01 basin ledger options:
  A basin authority: A1 | A2 | revise <named change>
    A1 latitude cap: 40 | 60
    A1 marginal seas: <in/out for Red Sea, Persian Gulf, Black Sea, Marmara>
    A1 NA/ENP divide: stepped | 90W meridian
    A1 South Pacific east of 120W: excluded | unsupported
  B conventions: proposed set | revise <named change>
  C ocean mask: C1 | C2 | C3 | revise <named change>
    C3 between-path spread abstention: none | <tolerance>
  D sea ice: D1 | D2 <threshold> | revise <named change>
  D error field: D-e1 | D-e2 | D-e3
  E operator order: adopt steps 1-7 unchanged | revise <named step>
    E transform placement: E-a | E-b
```

Once recorded, the selections are copied into the manifest section 3 ledger with
their date, and the ledger goes to the independent reviewer. The hold remains in
force until the whole manifest is complete, reviewed, and separately accepted
under Decision 0010.

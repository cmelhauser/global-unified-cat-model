# 0010 — GF4-DP-01 H01 controlled-study design acceptance and execution hold

Status: accepted, scope-limited
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decisions 0004, 0005, 0007, 0008, and 0009 accepted
Evidence snapshot: `3270f9f6f15beec909b837c2ec8bc853a3738e2b`
Acceptance: 2026-08-10 — Christopher Melhauser, explicit `Accept` response to
the GF4-DP-01-H01 owner decision in this task

## Context and corpus evidence

The exact [GF4-DP-01 H01 package](../GF4_DP_01_REVIEW_PACKAGE.md) is a
bounded, context-only descriptive study of monthly OISST v2.1
sea-surface-temperature anomalies and monthly mean-flow 200–850-hPa
vertical-wind-difference anomalies, evaluated separately through an ERA5-final
reference path and a MERRA-2 structural-sensitivity path. It uses the accepted
GF1/GF2/GF3 governance and does not define a tropical-cyclone or other peril
endpoint, prediction, causal relationship, validation claim, production grid,
or generative model.

The package deliberately retained product-specific access, terms, request,
lineage, crosswalk, retention, resource, and review fields as unresolved. The
owner has accepted the research design, not an assertion that those fields have
already been satisfied.

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Accept the exact H01 study design with a hard pre-execution hold | Fixes the question, support, candidate H01-only source roles, and safeguards while preserving a separate access/execution gate |
| B | Revise H01 | Leaves the design editable and execution held |
| C | Decline H01 | Leaves GF4-DP without an accepted design |

## Decision and rationale

**Option A is accepted.** The study design in
`GF4_DP_01_REVIEW_PACKAGE.md` is now the accepted H01 design. Its candidate
roles are scoped **only** to this future H01 study:

- OISST v2.1: SST context/diagnostic;
- ERA5 final monthly pressure-level winds: reference context path; and
- MERRA-2 monthly pressure-level winds: structural-sensitivity path.

This is not global product selection, an independent-validation verdict, a
terms conclusion, or a permission to reuse any product outside H01. The
accepted design preserves the finite 1982–2024 period, source-native
basin/ocean summaries, monthly mean-flow vector wind difference, blocked
evaluation, and non-causal/non-peril result boundary.

## Mandatory pre-execution hold

No primary-data retrieval, account or credential use, terms acceptance, cache,
analysis, numerical result, or scientific claim is authorized by this record.
Those actions require a complete
[H01 execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md) and a separate
explicit owner acceptance of that manifest.

Before that later acceptance, the manifest must provide and resolve:

1. exact source asset/request identifiers, final-vintage/as-of rules, official
   terms versions, attribution, permitted-use and retention conclusions, and
   the owner-authorized terms decision;
2. a versioned lineage DAG and pairwise verdicts, including the existing
   `unproven` OISST-to-reanalysis restrictions and the ERA5–MERRA-2
   sensitivity-only restriction;
3. a versioned basin × ocean-mask/crosswalk ledger, QC/operator order,
   holdouts, development split, purge/embargo, uncertainty/multiplicity plan,
   and abstention criteria;
4. manifest, checksums, raw/derived retention locations outside Git,
   environment lock, resource/chunk plan, synthetic sparse-safety rehearsal,
   and independent reproducibility reviewer; and
5. an explicit owner `accept`, `revise`, or `decline` response to the completed
   execution manifest.

## Validation and uncertainty consequences

The accepted design retains the GF3 result classes `unsupported`,
`exploratory`, and `replicated descriptive`. ERA5–MERRA-2 agreement cannot be
called validation; any unstable sign, magnitude, support, source sensitivity,
or effective-block result must be reported as unsupported. No result may
contribute to GF5 until the authorized execution, its documented results, and
independent reproducibility review are complete.

## Data licence/access consequences

No provider agreement, public-data use condition, credential, license,
retention right, or derivative/distribution conclusion is accepted here. The
owner remains the named decision-maker for those terms in the future execution
manifest. Public landing pages and citations remain evidence, not access
authorization.

## Implementation boundary

This decision fixes a research design and authorizes only documentation needed
to complete its execution manifest. It does not authorize data-bearing
execution, a production cache/grid/schema/pipeline, a peril method, GF5, or
peril-local D2--D7 work. The project stops at this documented handoff unless a
later owner instruction authorizes the execution-manifest work.

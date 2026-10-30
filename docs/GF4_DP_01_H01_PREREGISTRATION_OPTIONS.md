# GF4-DP-01 H01 statistical pre-registration — owner option set

Status: decision aid; the owner selected from it on 2026-09-22 and the
selections are recorded in
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3, not here. The hard
pre-execution hold on H01 is unchanged; no provider terms, account, credential,
request, retrieval, cache, code, analysis, or result is authorized by this
document or by the selections
Date: 2026-09-22 (selections recorded the same day)
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Target artifact: [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
section 3 pre-registration checklist
Governing controls: [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md)
sections 3--5 and the
[GF3 dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md)
Companion: [basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md)

## Recorded outcome

On 2026-09-22 the owner selected **P1-a, P2-a, P2-c, P3-a, the proposed P4 set,
P5-a, P5-d, P6-a, and the proposed P7 set** — the recommendation on every line.
Update 2026-10-03: P6-a was superseded by R2 option (b), a RONI regime
sensitivity; four sources and 14 lineage arrows (manifest section 3).
The exact values are written into
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3 and summarised in the
[owner review package](GF4_DP_01_H01_OWNER_REVIEW.md). The statistical lock is
therefore an answered owner decision; it is not independently reviewed, and it
authorizes nothing.

Two consequences follow immediately and are recorded in the manifest:

1. Selecting P4 makes a deterministic seed scope mandatory before execution.
   The generator is recorded; per-stratum seed values are not, and they cannot
   be chosen at run time.
2. Production-era sensitivity still depends on the OISST sea-ice and error rule,
   which is part of the
   [basin ledger decision](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md). That rule
   was selected on 2026-10-01 and is recorded in the manifest.

The rest of this document is retained unchanged as the record of what was
considered and why, so the reviewer can see the alternatives that were
available at the time of the choice.

## Purpose and hard boundary

The [owner review package](GF4_DP_01_H01_OWNER_REVIEW.md) records required owner
choice 4, the *statistical lock*, as open, and notes that the design lock
deliberately does not invent its values. This document does not invent them
either. It states the remaining alternatives and their consequences so the
choice is a selection rather than a blank field.

Nothing here selects a method, threshold, or level. No calculation is performed
and no data exists to perform one on; every number below is either a value the
owner has already recorded or an arithmetic consequence of the frozen calendar,
derived from dates alone. An option marked *proposed* is the AI contributor's
recommendation, carrying no authority until the owner records it in the
manifest and the independent reviewer accepts it.

## What is already recorded

These are inputs, not choices to reopen. The owner recorded them on
2026-08-11 and they are carried in the manifest:

- E1 1982--1996 development; T1 1997--2010 and T2 2011--2024 outer holdouts;
  minimum three-month purge and embargo on both sides of each boundary;
- UTC `DJF`, `MAM`, `JJA`, `SON` strata, fixed before evaluation;
- raw, development-only season-adjusted, and development-only detrended
  transforms; same-month Pearson primary, Spearman robustness, vector magnitude
  secondary;
- FDR `q = 0.05`; complete 12-month calendar-year block resampling;
- at least 12 eligible season-years and 10 effective blocks; and
- `0.20` temporal and `0.15` source/crosswalk correlation tolerances.

## Open sub-decisions

| ID | Sub-decision | Manifest requirement |
|---|---|---|
| P1 | Exact inner split inside E1 | Exact development chronology and inner split |
| P2 | Season-year convention and block unit | Effective-block threshold; resampling |
| P3 | Effective-support rule | Numeric effective-support rule and rationale |
| P4 | Resampling method, replicates, interval, seed | Resampling; seed scope in manifest section 4 |
| P5 | Multiplicity family membership and procedure | Multiplicity control at `q = 0.05` |
| P6 | Climate-regime treatment | Climate-regime handling |
| P7 | Stability comparison statistic and result-class criteria | Inspectable stability and abstention thresholds |

## P1. Inner split inside E1

The design lock proposes fitting on 1982-01--1989-12 and tuning on
1990-01--1996-12, with the same two-sided three-month treatment at the inner
boundary. Applying `P = 3` gives exactly:

| Segment | Months | Effect of the purge and embargo |
|---|---|---|
| Inner fit | 1982-01 -- 1989-09 | 1989-10 -- 1989-12 purged from fitting |
| Inner tune | 1990-04 -- 1996-12 | 1990-01 -- 1990-03 embargoed from tuning |

| Option | Design | Trade-off |
|---|---|---|
| P1-a (proposed) | The single forward split above | Simplest to state, audit, and mechanically test; one tuning segment of 81 months |
| P1-b | Rolling-origin inner folds inside E1, e.g. three successive forward origins | More tuning evidence and a stability read inside development, but each fold is shorter, the purge is paid three times, and the multiplicity family grows before the outer folds are touched |

P1-a is proposed because H01 tunes very little: the transforms are fixed
families, not searched hyperparameters. Rolling origins buy resolution that
this design has no use for.

## P2. Season-year convention and block unit

`DJF` spans a calendar-year boundary, so "calendar-year block" is ambiguous for
one of the four strata. The manifest must say what a block is before anything
is resampled.

| Option | Rule | Trade-off |
|---|---|---|
| P2-a (proposed) | Season-year blocks: a `DJF` season-year is labelled by its January year and contains the preceding December | Keeps each block a physically contiguous season; the December of a boundary year is assigned unambiguously to one side |
| P2-b | Strict calendar-year blocks | Splits every `DJF` season across two blocks, which breaks the within-season dependence the block is supposed to preserve |

A second, separable choice is whether a season-year needs all three months to
be eligible:

| Option | Rule | Consequence at the fold boundaries |
|---|---|---|
| P2-c (proposed) | Complete season-years only | `DJF` and `MAM` lose their first season-year in each outer fold; see the count below |
| P2-d | Month-level eligibility, partial season-years allowed | Retains two of three months in the affected season-years, at the cost of unequal block sizes entering the resampling |

Under P2-a and P2-c, the frozen calendar gives exactly:

| Stratum | T1 eligible season-years | T2 eligible season-years |
|---|---|---|
| `DJF` | 13 (1998--2010; 1997 lost to the embargo) | 13 (2012--2024) |
| `MAM` | 13 (1998--2010; 1997-03 embargoed) | 13 (2012--2024) |
| `JJA` | 14 (1997--2010) | 14 (2011--2024) |
| `SON` | 14 (1997--2010) | 14 (2011--2024) |

Every stratum clears the recorded 12-season-year minimum, but `DJF` and `MAM`
clear it by one. That margin matters for P3: an effective-support rule that
discounts for autocorrelation can take those strata below the recorded
10-effective-block floor, which is an abstention, not a reason to relax the
floor afterwards.

## P3. Effective-support rule

The recorded floor is "10 effective blocks". The method for counting them is
not recorded, and the design lock requires a numeric rule with a rationale.

| Option | Rule | Trade-off |
|---|---|---|
| P3-a (proposed) | Effective blocks = eligible complete season-years, after abstention, with no autocorrelation discount; report the lag-1 autocorrelation of the season-year block means alongside it as a diagnostic | Transparent, computable from the calendar and the coverage diagnostics alone, and impossible to tune; the autocorrelation is reported rather than folded into the count |
| P3-b | Discount the block count by an AR(1)-style factor estimated from the block means | Acknowledges serial dependence in the count itself; but the factor is estimated from short series (13--14 blocks), so it is noisy, and it must be estimated development-only to avoid using holdout information |
| P3-c | Estimate an effective sample size from the monthly series within each stratum | Uses more data; conflates within-season and between-year dependence, and the monthly series inside a season is only three points per year |

P3-a is proposed because with 13--14 blocks any estimated discount factor is
itself unstable, and a noisy discount applied to a hard floor turns an
abstention decision into a coin flip. Reporting the autocorrelation separately
preserves the information without letting it move the threshold.

## P4. Resampling, intervals, and seed

The recorded choice is complete 12-month calendar-year block resampling, read
here under P2-a as season-year blocks.

| Sub-choice | Options | Proposed |
|---|---|---|
| Block scheme | Non-overlapping season-year blocks, or a moving/circular block bootstrap | Non-overlapping, matching the recorded choice |
| Replicates | A declared fixed count | 10 000 |
| Interval | Percentile on the Fisher `z` scale, back-transformed; or basic; or BCa | Percentile on Fisher `z` |
| Interval level | A declared level | 95% |
| Generator and seed | Named generator and a seed recorded per stratum before execution | PCG64, seed recorded in manifest section 4 |

Selecting any resampling option forces a change to manifest section 4, which,
as of 2026-09-22, recorded **no deterministic seed scope** because nothing stochastic
existed (the owner-confirmed seed scope and R1 permutation-null seed stream are
now recorded in manifest section 4). The seed and generator must be recorded there before execution, not
chosen at run time.

BCa is not proposed: its acceleration term is estimated by jackknife over
blocks, and with 13--14 blocks that estimate is unreliable enough to make the
interval worse rather than better.

## P5. Multiplicity family and procedure

The design lock requires a fixed family enumerated before execution, over
basin/season × component × source path × fold × transform × measure ×
crosswalk sensitivity. Enumerated in full under the recorded choices, that
family is roughly 8 × 4 × 2 × 2 × 2 × 3 × 2 × 3 ≈ 4 600 tests, which would
leave the primary question buried among its own sensitivities.

The real choice is which axes are *inside* the controlled family and which are
reported as predeclared sensitivities, adjusted or not, that can never upgrade
a result class.

| Option | Family | Size | Trade-off |
|---|---|---|---|
| P5-a (proposed) | Primary only: basin × season × component × outer fold, on the ERA5 reference path, season-adjusted transform, Pearson, baseline crosswalk | 8 × 4 × 2 × 2 = 128 | Controls the family the conclusions are drawn from; everything else is reported unadjusted and explicitly labelled as sensitivity, never as a finding |
| P5-b | Everything in one family | ≈ 4 600 | Formally conservative, but MERRA-2 and the crosswalk variants are *designed* to duplicate the primary test, so they inflate the family with near-copies and cost most of the power |
| P5-c | Per-fold families, controlled separately | 64 each | Each fold reads independently; the cross-fold stability claim then spans two separately controlled families, which weakens exactly the claim H01 is about |

Procedure, at the recorded `q = 0.05`:

| Option | Procedure | Trade-off |
|---|---|---|
| P5-d (proposed) | Benjamini--Yekutieli | Valid under arbitrary dependence, which is the honest description of 128 tests across neighbouring basins and seasons; costs power by the harmonic factor, about 5.4 at a family of 128 (corrected 2026-09-29 from 5.8; H₁₂₈ ≈ 5.43) |
| P5-e | Benjamini--Hochberg | More power, but its guarantee needs independence or positive regression dependence, which is not demonstrated here and would itself need an argument the reviewer must accept |
| P5-f | Resampling-calibrated FDR using the block-resampling null | Adapts to the actual dependence; adds a substantial machinery and calibration burden to a study whose result classes are descriptive |

P5-a with P5-d is proposed: a small, honest family under a procedure that does
not require a dependence assumption nobody can verify before the data exist.

## P6. Climate-regime treatment

The manifest lists climate-regime treatment as open. Conditioning on a regime
index would introduce a fourth data source, with its own terms review, lineage
arrows, and pairwise-independence verdicts.

| Option | Treatment | Trade-off |
|---|---|---|
| P6-a (proposed) | Out of scope for H01. Record regime non-stationarity as a stated limitation of every result | Keeps the source list at three and the lineage DAG at its current 11 arrows; the limitation is explicit rather than implied |
| P6-b | Add a regime index as a conditioning stratum | Physically informative, but it reopens source selection, requires new terms and lineage work, expands the multiplicity family, and cuts the season-years per stratum into regime phases well below the recorded floors |
| P6-c | Report a regime overlay descriptively after the primary results | Presented as "just context", it is a post hoc stratification of the same tests and invites exactly the reading the result classes prohibit |

P6-a is proposed. A regime question is a legitimate later study with its own
design; it is not a free addition to this one.

Update 2026-10-03: P6-a was superseded by R2 option (b), a RONI regime
sensitivity; four sources and 14 lineage arrows (manifest section 3), not the
three sources and 11 arrows stated in the table above.

## P7. Stability comparison and result classes

The recorded tolerances are `0.20` across time and `0.15` across source and
crosswalk. What is not recorded is the statistic they apply to, or what else a
stratum must satisfy to be called replicated.

| Sub-choice | Options | Proposed |
|---|---|---|
| Comparison scale | Raw correlation difference, or difference on the Fisher `z` scale | Raw difference, with the `z`-scale difference reported alongside |
| Sign | Required to match across folds and paths, or not required | Required |
| Interval | Required to overlap across folds and paths, or not required | Required |

Raw difference is proposed for the threshold itself because the recorded
tolerances are stated in correlation units and should be applied in the units
they were set in; the `z`-scale difference is reported so the reviewer can see
where a raw tolerance is strict or lax.

Proposed result-class criteria, converting the design lock's qualitative table
into inspectable conditions per stratum:

| Class | Conditions, all required |
|---|---|
| Unsupported | Coverage below 90%, or fewer than 12 eligible season-years, or fewer than 10 effective blocks, or a required fold not evaluable |
| Exploratory | Supported, and the primary diagnostic survives BY control in at least one fold, but a temporal, source, or crosswalk tolerance is exceeded, or a sign flips, or intervals do not overlap |
| Replicated descriptive | Supported in both folds; sign matches; intervals overlap; temporal difference ≤ 0.20; source and crosswalk differences ≤ 0.15; survives BY control in both folds |

No class is a causal, predictive, validation, hazard, or generative statement,
and ERA5--MERRA-2 agreement remains structural sensitivity under every class.

## What still remains after these choices

1. Exact method identifiers and versions for every procedure named above,
   recorded with the ledger version;
2. the seed scope and generator written into manifest section 4, which the
   choice of any resampling method makes mandatory;
3. the basin ledger itself — this document assumes eight reporting strata but
   does not depend on which geometry produces them; and
4. the independent reviewer's per-section disposition.

Nothing here reduces the remaining source, terms, lineage, retention, or review
work, and none of it may begin before the manifest is complete and separately
accepted under Decision 0010.

## Owner response template

This records a statistical pre-registration selection for manifest completion.
It is not an execution decision, and it does not lift the hold.

```text
H01 pre-registration options:
  P1 inner split: P1-a | P1-b | revise <named change>
  P2 block unit: P2-a | P2-b ; eligibility: P2-c | P2-d
  P3 effective support: P3-a | P3-b | P3-c | revise <named change>
  P4 resampling: proposed set | revise <named field>
  P5 family: P5-a | P5-b | P5-c ; procedure: P5-d | P5-e | P5-f
  P6 climate regime: P6-a | P6-b | P6-c
  P7 stability: proposed set | revise <named field>
```

Once recorded, the selections are copied into the manifest with their date, and
the completed pre-registration goes to the independent reviewer with the
ledger.

# Documentation index (GUCM-H v0.2.0, in development)

Active branch: **`develop`**. AI collaborator: **theonlymuffinbot**.
Branch, tag, and release structure: [RELEASE_PROCESS.md](RELEASE_PROCESS.md).
What happens next (owner downloads, Stage C gate, promotion, v0.2.0, Stage D): [NEXT_STEPS.md](NEXT_STEPS.md).

**Current decision state:** D0/D1/GF0/GF1/GF2/GF3 and synthetic GF4-A are
accepted; the [GF4-A synthetic control record](GF4_A_SYNTHETIC_REHEARSAL.md)
has passed without data. Decisions 0007 and 0008 accept GF1/GF2 governance only. Decision 0010
accepts the GF4-DP-01-H01 research design with a hard pre-execution hold;
candidate sources have proposed H01-scoped roles only, not global source or
product acceptance. Owner H01-only terms decisions for OISST/ERA5 are recorded,
and Decision 0011 permits only the owner's Earthdata account/terms review; no
data retrieval, cache, analysis, scientific result, GF5 handoff, or peril-local
D2--D7 work is authorized beyond H01 Stages A to C (Stage D is held). The owner accepted the exact
execution manifest on 2026-10-04 after two independent-review rounds, which
lifted the hold for Stage A first: code on synthetic fixtures, a new
environment lock, and the configuration digest. Stage A was completed on
2026-10-05, and its gate record ends the manifest. Stage B was authorized the same day and completed on 2026-10-14: its files are
verified, ledger `1.0.0` is frozen, and the Stage B gate record is in the
manifest. Stage C (dynamic data: OISST, ERA5 winds, MERRA-2) was authorized on
2026-10-14 and is in progress: the owner runs every provider download, and the
AI then verifies, freezes ledger `1.1.0`, and records the gate. Stage D (the
analysis run) stays held until the Stage C gate and the owner's go-ahead; no
H01 analysis or result exists.

Five documentation-only H01 companion records now supply access, lineage,
design-lock, basin-option, and pre-registration-option evidence for that
manifest. They do not resolve provider terms,
credentials, retention, exact asset/request identity, execution, or any later
gate.

| Doc | Role |
|-----|------|
| [PLAN.md](PLAN.md) | Master build plan (start here for strategy) |
| [MANUSCRIPT_ATTRIBUTION.md](MANUSCRIPT_ATTRIBUTION.md) | Reusable manuscript/report attribution and composite AI model-provenance statement |
| [GLOBAL_FOUNDATION_PLAN.md](GLOBAL_FOUNDATION_PLAN.md) | GF0 sequence; accepted GF1/GF2/GF3 governance and GF4-A; H01 design accepted; execution staged under the accepted manifest (Stage D held) |
| [GLOBAL_FOUNDATION_OWNER_REVIEW.md](GLOBAL_FOUNDATION_OWNER_REVIEW.md) | Owner-review evidence for accepted GF1/GF2 governance and the H01 design decision |
| [GF4_DP_01_REVIEW_PACKAGE.md](GF4_DP_01_REVIEW_PACKAGE.md) | Accepted H01 research design; candidate sources retain H01-scoped proposed roles only |
| [GF4_DP_01_EXECUTION_MANIFEST.md](GF4_DP_01_EXECUTION_MANIFEST.md) | Owner-accepted (2026-10-04) exact execution manifest: Stage A and Stage B complete, Stage C in progress, Stage D held; holds the gate records and the draft Stage D runbook |
| [GF4_DP_01_H01_OWNER_REVIEW.md](GF4_DP_01_H01_OWNER_REVIEW.md) | Recorded owner decisions behind the accepted manifest; records scoped choices but never authorizes execution |
| [GF4_DP_01_H01_ACCESS_AUDIT.md](GF4_DP_01_H01_ACCESS_AUDIT.md) | Documentation-only official-source/access evidence; Decision 0011 permits only the owner's Earthdata account/terms review, not a data or retention decision |
| [GF4_DP_01_H01_LINEAGE_AUDIT.md](GF4_DP_01_H01_LINEAGE_AUDIT.md) | Documentation-only provenance and pairwise-restriction evidence; no validation or execution conclusion |
| [GF4_DP_01_H01_EXECUTION_DESIGN.md](GF4_DP_01_H01_EXECUTION_DESIGN.md) | Proposed no-data support, split, UQ, reproducibility, and review locks for completing the manifest |
| [GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md) | Documentation-only option set for the basin/ocean-mask support decision; the owner's 2026-10-01 selection from it, made by delegation, is recorded in the manifest; authorizes nothing |
| [GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md) | Option set for the statistical pre-registration; the owner selected from it on 2026-09-22 and the values live in the manifest. Authorizes nothing |
| [GF4_A_SYNTHETIC_REHEARSAL.md](GF4_A_SYNTHETIC_REHEARSAL.md) | Passed Decision 0006 synthetic-only control record; no data or H01 execution authority |
| [GF4_CONTROLLED_STUDY_PACKAGE.md](GF4_CONTROLLED_STUDY_PACKAGE.md) | Accepted GF4-A synthetic scope and data-bearing GF4-DP-01 acceptance requirements |
| [GLOBAL_VARIABLE_ONTOLOGY.md](GLOBAL_VARIABLE_ONTOLOGY.md) | Accepted GF1 source-agnostic physical-variable governance; no variable/product/method selection |
| [REANALYSIS_SELECTION_PROTOCOL.md](REANALYSIS_SELECTION_PROTOCOL.md) | Accepted GF2 source-role, terms, vintage, and lineage governance; no source selection |
| [GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md) | Accepted GF3 governance: association, tail, blocking, and nonstationarity safeguards |
| [REGIONALIZATION_FRAMEWORK.md](REGIONALIZATION_FRAMEWORK.md) | Accepted GF3 governance: versioned global-to-regional crosswalk and transfer framework |
| [PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) | Canonical all-peril shared-context, regionalization, validation, and cross-peril boundary map |
| [GLOBAL_CONTEXT_CONTRACT.md](GLOBAL_CONTEXT_CONTRACT.md) | Documentation-only future GF5 handoff contract for shared context |
| [GLOBAL_FOUNDATION_EVIDENCE_SYNTHESIS.md](GLOBAL_FOUNDATION_EVIDENCE_SYNTHESIS.md) | Evidence summary and remaining Global Foundation gates |
| [PHASE_1_SYNTHESIS.md](PHASE_1_SYNTHESIS.md) | Initial evidence findings and owner decision queue |
| [RECENT_EVIDENCE_SYNTHESIS.md](RECENT_EVIDENCE_SYNTHESIS.md) | 2023--2026 recency pass and state-of-the-art decision gates |
| [DECISION_REGISTER.md](DECISION_REGISTER.md) | Ordered owner decisions and approval dependencies |
| [PRE_DECISION_READINESS.md](PRE_DECISION_READINESS.md) | Audit snapshot: accepted GF1/GF2/GF3 governance, GF4-A, and H01 design; execution/GF5 still gate implementation |
| [PILOT_DECISION_PACKAGE.md](PILOT_DECISION_PACKAGE.md) | Generic controlled D2--D7 proposal and acceptance template |
| [decisions/0002-global-retrospective-tc-wind-pilot-intent.md](decisions/0002-global-retrospective-tc-wind-pilot-intent.md) | Accepted global retrospective TC wind-pilot intent |
| [decisions/0003-tc-wind-pilot-package-readiness.md](decisions/0003-tc-wind-pilot-package-readiness.md) | Paused TC D2--D7 package; it resumes only after the GF5 handoff |
| [decisions/0004-global-foundation-resequencing.md](decisions/0004-global-foundation-resequencing.md) | Accepted GF0 decision: global research applies to every in-scope peril before regional/peril pilots |
| [decisions/0005-gf3-descriptive-dependence-governance.md](decisions/0005-gf3-descriptive-dependence-governance.md) | Accepted GF3 descriptive dependence/regionalization governance; no data or numerical results |
| [decisions/0006-gf4a-synthetic-protocol-rehearsal.md](decisions/0006-gf4a-synthetic-protocol-rehearsal.md) | Accepted synthetic GF4-A rehearsal only; it does not authorize the data-bearing GF4-DP-01 study |
| [decisions/0007-gf1-global-variable-governance.md](decisions/0007-gf1-global-variable-governance.md) | Accepted GF1 physical-variable and leakage governance only |
| [decisions/0008-gf2-global-source-role-governance.md](decisions/0008-gf2-global-source-role-governance.md) | Accepted GF2 source-role, terms, and lineage governance only |
| [decisions/0009-gf4dp01-package-preparation-authorization.md](decisions/0009-gf4dp01-package-preparation-authorization.md) | Scope-limited authorization to prepare the proposed GF4-DP-01 review package only |
| [decisions/0010-gf4dp01-h01-design-acceptance.md](decisions/0010-gf4dp01-h01-design-acceptance.md) | Accepted H01 research design with a hard pre-execution hold; no execution authority |
| [decisions/0011-gf4dp01-h01-earthdata-terms-review.md](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) | Accepted owner-only Earthdata account/terms review exception; no data action |
| [EVIDENCE_SEARCH_MANIFEST.md](EVIDENCE_SEARCH_MANIFEST.md) | Search cutoff, screening rules, completed lanes, and known gaps |
| [PILOT_PERIL_COMPARISON.md](PILOT_PERIL_COMPARISON.md) | Evidence-readiness comparison; TC selected for design only |
| [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md) | Repeatable corpus discovery, screening, and quality protocol |
| [VALIDATION_PRE_SPECIFICATION.md](VALIDATION_PRE_SPECIFICATION.md) | Cross-peril validation roles, splits, and leakage controls |
| [UNCERTAINTY_TAXONOMY.md](UNCERTAINTY_TAXONOMY.md) | Required uncertainty categories for later decisions and reports |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Target repository and contract architecture |
| [AGENT_OPERATING_MODEL.md](AGENT_OPERATING_MODEL.md) | Parallel-agent work model and integration rules |
| [AGENT_HANDOFF.md](AGENT_HANDOFF.md) | Canonical pickup guide for Cursor, Claude, Codex, ChatGPT, and human collaborators |
| [DOCUMENTATION_REVIEW.md](DOCUMENTATION_REVIEW.md) | Latest (2026-09-29) documentation/handoff consistency review and intentionally open owner gates |
| [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md) | Immutable macOS ARM64 development environment, integrity check, and new-lock protocol |
| [ai_instructions.md](ai_instructions.md) | Always / never for agents |
| [GIT_REMOTES.md](GIT_REMOTES.md) | Origin-only remotes |
| [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md) | Public data-lead inventory and admission state machine |
| [data_inventory/](data_inventory/) | Product-level access, coverage, and provenance records |
| [literature_review.md](literature_review.md) | Living corpus index |
| [methodology.md](methodology.md) | Method status, cited options, and decision framework |
| [reproduce.md](reproduce.md) | Reproducibility notes |
| [RUN_NOTES.md](RUN_NOTES.md) | Operator run state |
| [research_corpus/](research_corpus/) | Bibliographic records + notes |
| [decisions/](decisions/) | Proposed, accepted, rejected, and superseded technical/scientific decisions |
| [../schemas/](../schemas/) | Versioned machine-readable contracts |

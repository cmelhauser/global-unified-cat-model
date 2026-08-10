# Phase 1 research-corpus protocol

Status: initial and recency passes complete; active for bounded evidence maintenance
Date: 2026-08-09
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot

## Purpose

This protocol makes the research-first gate repeatable. It governs discovery,
screening, recording, and synthesis of evidence for hazard-only GUCM-H stages.
It does not select methods or datasets.

## Discovery sources and search families

Use primary papers, official provider catalogues, official data documentation,
and open assessment reports. Search by each peril together with: `hazard`,
`event catalogue`, `validation`, `uncertainty`, `reanalysis`, `observation`,
and the relevant public product names. Record the exact stable URL/DOI in every
card. Use a current web check for access/terms and record the access date where
the source is an operational product.

## Inclusion and exclusion

Include a source only when it materially supports one or more of: hazard output
definition, physical/statistical method option, public input, independent
validation, uncertainty treatment, or reproducible execution.

Exclude or explicitly screen out sources that are paywalled without a usable
open record, have incompatible dataset terms, concern exposure/loss, or concern
earthquake/tsunami/volcanic hazards. A published paper can remain useful even
when its underlying dataset is screened out; document that distinction.

## Required evidence-card fields

Every source card must contain a citation and stable access link, access/reuse
status, peril/domain scope, proposed role, unselected method/data options,
validation and leakage implications, limitations/uncertainty, and the exact
GUCM-H decision it supports. Product-level details additionally belong in
`docs/data_inventory/`.

## Quality checks

1. Do not claim that public viewing equals an implementation-compatible licence.
2. Keep a source used to fit a model separate from claimed independent
   validation unless a documented lineage analysis shows otherwise.
3. Preserve regional and temporal coverage gaps; do not label a regional source
   as global evidence.
4. Record rejected products/options in the corpus or controlled data inventory.
5. A corpus card without a decision boundary is incomplete, even if cited.

## Phase 1 completion evidence

Each in-scope peril, shared multi-peril/dependence, and governance needs a
complete first evidence card. Each data lead that remains eligible needs a
product-level inventory record. The literature review must link all cards, and
the synthesis must distinguish established evidence from owner decisions still
required. Subsequent corpus expansion is continuous, but a pilot decision may
proceed when these conditions are met for the selected peril.

The completed-pass scope, cutoff, screening rules, and retained gaps are
recorded in [EVIDENCE_SEARCH_MANIFEST.md](EVIDENCE_SEARCH_MANIFEST.md). Update
that manifest when a new source changes a decision boundary, data-access
conclusion, or known gap.

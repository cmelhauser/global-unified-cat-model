# Decision records

Use this directory for immutable, reviewable decisions that cross a peril,
contract, data source, or validation boundary. The record is accepted only when
the maintainer explicitly approves it; drafts do not authorize implementation.

Create `NNNN-short-title.md` using this structure:

```markdown
# NNNN — Decision title

Status: proposed | accepted | rejected | superseded
Date: YYYY-MM-DD
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot

## Context and corpus evidence
## Options considered
## Decision and rationale
## Validation and uncertainty consequences
## Data licence/access consequences
## Implementation boundary
```

Record grid, ClimateState, sparse schema, primary-data, method, validation, ML,
and release decisions here. Link supporting corpus records and the affected
sections of `docs/PLAN.md`.

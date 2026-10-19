# GF4-A synthetic protocol and reproducibility rehearsal record

Status: passed — synthetic-only control record; no H01 execution authority
Date: 2026-08-11
Owner authority: [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md)
AI contributor: theonlymuffinbot

## Scope and non-actions

This record exercises only the accepted Decision 0006 GF4-A controls. Its
implementation is the pure in-memory
[`scripts/gf4a_synthetic_rehearsal.py`](../scripts/gf4a_synthetic_rehearsal.py)
module and its offline
[`tests/test_gf4a_synthetic_rehearsal.py`](../tests/test_gf4a_synthetic_rehearsal.py)
test. Both operate solely on labelled synthetic identifiers, integer periods,
and arithmetic resource declarations.

The module performs no file, network, provider, credential, source-selection,
or primary-data action. It is not imported by `run_pipeline.py`, is not a
pipeline stage, and creates neither a cache, grid, schema, H01 artifact, nor a
scientific result. The control digest below is a hash of a synthetic control
declaration, not a source or output checksum.

## Fixed synthetic controls exercised

| Control | Synthetic input / invariant | Observed pass result |
|---|---|---|
| Declaration boundary | Required synthetic-only, no-dense, chunk, event-split, purge, and multiplicity declarations plus all nine proposed Global Context Contract field groups must be present | Missing or non-synthetic/dense declarations fail closed |
| Resource arithmetic | One time step; `8 × 16` synthetic tile; 3 values/cell; 8 bytes/value; 2 concurrent buffers | Upper-bound arithmetic estimate: 6,144 bytes, below the declared 2 GiB ceiling; no array is allocated |
| Tiled streaming | Synthetic `64 × 128` identifier domain with `8 × 16` bounds | 64 streamed tile-bound records; no dense domain is materialized |
| Complete-event split | Four opaque synthetic event IDs, with one held out | `synthetic-event-4` wholly held out; no event appears in both partitions |
| Temporal purge | Development periods 1–12; holdout periods 13–14; purge 2 | Periods 1–10 retained; periods within the purge distance excluded |
| Multiplicity workflow | Two fully labelled synthetic coordinates | Non-empty, unique family accepted; duplicate/non-synthetic coordinates fail closed |
| Resume bookkeeping | 64 synthetic tile bounds; 63 complete | Resume index is 63 with no checkpoint or cache written |

The fixed declaration digest was
`c67c2b8a506fb19f35a82225ca4d54d43073e782ac8705e68eb97c624aaa3c2c`.

## Reproducibility record

The following commands passed on 2026-08-11 in the repository virtual
environment:

```bash
./.venv/bin/python -m pytest -q tests/test_gf4a_synthetic_rehearsal.py \
  -p pytest_cov --cov=scripts.gf4a_synthetic_rehearsal \
  --cov-report=term-missing --cov-fail-under=100
./.venv/bin/python -m ruff check scripts/gf4a_synthetic_rehearsal.py \
  tests/test_gf4a_synthetic_rehearsal.py
./.venv/bin/python -m ruff format --check scripts/gf4a_synthetic_rehearsal.py \
  tests/test_gf4a_synthetic_rehearsal.py
./.venv/bin/python -c 'from scripts.gf4a_synthetic_rehearsal import run_synthetic_rehearsal; print(run_synthetic_rehearsal())'
```

Recorded execution environment: Python `3.12.13`, Darwin `25.6.0` on `arm64`,
and Ruff `0.16.2`. That is the environment of this dated 2026-08-11 pass and is
deliberately not updated. The control digest was later reproduced
**byte-identically** under the refreshed Python `3.12.14` / Ruff `0.16.4` stack
during the 2026-08-22 [environment lock refresh](ENVIRONMENT_LOCK.md), and
again at code revision `5c9f1c610625c59500cc92a3a2b39645e7e438ef` on
2026-08-24; the rehearsal has no stochastic component, so these are exact-match
checks. The full repository quality gate must be rerun for the commit that
carries this record.

## Interpretation boundary and remaining gate

This pass validates only synthetic process controls. It does not demonstrate
that an H01 data-bearing workload fits the 2 GiB ceiling, select an H01 source,
accept a provider term, settle the exact WGS84 basin/ocean-mask ledger, create
or bind an environment lock to an H01 manifest, name an independent reviewer,
or authorize H01 execution. The separate dated development lock is documented
in [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md); it remains only one input to a
future completed H01 manifest.

The H01 owner-only evidence, including the Earthdata account/terms review
permitted by [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md),
was recorded on 2026-10-03. The basin/ocean-mask selection was
recorded on 2026-10-01 and the terms rows on 2026-10-03.
As of 2026-10-03 the execution manifest still needed every
remaining exact field and independent review before a separate owner decision
could be requested. Update 2026-10-18: both were completed and the owner accepted
the manifest on 2026-10-04; execution is staged (Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md)).

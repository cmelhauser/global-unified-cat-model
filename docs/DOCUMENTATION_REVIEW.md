# Repository documentation and handoff review

Review status: passed — documentation and handoff consistency only; no
scientific or data-execution gate changed

Reviewed: 2026-08-17 (supersedes the 2026-08-12 review)

AI contributor: theonlymuffinbot

Reviewed published baseline: `33e36988ea3f9cdf05cbb2d9c1cc269338de574a`

## Scope

This review checked the tracked README, agent instructions, handoffs, decision
register, H01 execution documents, reproducibility notes, licensing and
attribution records, release metadata, and CI/quality-gate definitions against
the accepted Decision 0001--0011 state and the current repository contents. It
verifies documentation integrity and navigation; it does not re-review provider
terms, create an Earthdata account, inspect an account, request or retrieve
data, or make a scientific conclusion.

## Verified current state

| Area | Verified statement |
|---|---|
| Decision boundary | GF0/GF1/GF2/GF3 governance and synthetic-only GF4-A are accepted; H01 design is accepted under a hard pre-execution hold. |
| H01 non-actions | No H01 data retrieval, cache, analysis, result, GF5 handoff, or peril-local D2--D7 work is authorized. |
| Owner-only action | Decision 0011 permits only Christopher Melhauser's Earthdata account/terms review. Its evidence remains required before the execution manifest can be completed. |
| Reproducibility | The immutable macOS ARM64 development environment lock is present and documented; it is not an H01 execution approval or a completed manifest binding. |
| Licensing and attribution | The Unlicense public-domain dedication, the courtesy-credit record, and the composite AI model-provenance statement agree across `LICENSE`, `AUTHORS.md`, `CITATION.cff`, `.zenodo.json`, `docs/MANUSCRIPT_ATTRIBUTION.md`, and every agent entry point. |
| Environment lock | `environment/osx-arm64-explicit.lock` still hashes to the SHA-256 recorded in `docs/ENVIRONMENT_LOCK.md`, and its Python, scientific, runtime, and development versions match that table. |
| Repository integrity | Local Markdown links, required policy files/phrases, corpus indexing, and release-metadata versions passed the repository check; the working tree is clean and build artifacts remain ignored. |
| Remote and CI | `origin` is the sole fetch/push remote. `main` and `v0.0.1` are identical at the reviewed baseline. (The `v0.0.1` branch was retired on 2026-08-23; active development is now `develop` and `v0.0.1` is an annotated tag. See [RELEASE_PROCESS.md](RELEASE_PROCESS.md).) The baseline commit's [CI run](https://github.com/cmelhauser/global-unified-cat-model/actions/runs/31971624654) completed successfully on 2026-08-16. |

## Corrections made by this review

1. The changelog did not record the 2026-08-16 public-domain dedication,
   courtesy-credit record, or composite AI model-provenance work. Those entries
   are now present.
2. `mypy` was a declared development dependency with a `[tool.mypy]`
   configuration, but neither CI nor `./scripts/quality_gate.sh` ran it, and it
   failed on `scripts/gf4a_synthetic_rehearsal.py`. The type error is fixed, the
   check now runs in both places, and `mypy` is pinned to the `2.3.0` recorded
   in the development lock. Runtime behavior is unchanged and coverage remains
   at 100%.
3. `.zenodo.json` carried neither the abstract nor the AI model-provenance note
   already published in `CITATION.cff`. Both are now recorded, and
   `scripts/check_policy_consistency.py` fails if the citation or archive
   version drifts from `pyproject.toml`.
4. The licensing, attribution, and provenance files were unguarded by the
   policy check and could drift silently. They are now required files with
   required phrases.
5. The prior review date was still advertised as current in `AGENTS.md`,
   `README.md`, and `docs/AGENT_HANDOFF.md` after later documentation commits.
   Those pointers now reference this review.

No owner decision, H01 authorization, provider-terms conclusion, data action,
scientific scope, CI Python matrix, or runtime dependency changed.

## Verification commands

The following read-only checks passed during this review before its final
quality gate:

```bash
./.venv/bin/python scripts/check_policy_consistency.py
shasum -a 256 environment/osx-arm64-explicit.lock
git fsck --no-dangling
git status --short --branch
git remote -v
gh run list --repo cmelhauser/global-unified-cat-model --limit 10
```

Run `./scripts/quality_gate.sh` after any documentation change and before a
commit. A future review must verify CI for the resulting commit separately;
historical green CI is not evidence for a newer SHA.

## Still intentionally open

- Decision 0011 account/terms evidence; exact MERRA-2 terms/access conclusion.
- Exact WGS84 basin/ocean-mask/support ledger and H01 implementation records.
- Exact H01 source/request, checksum, code/seed/configuration bindings.
- Named independent reproducibility reviewer and completed review.
- Separate owner acceptance of a complete H01 execution manifest.

Do not treat this review, the development lock, or the passed GF4-A rehearsal
as authority to remove any item from this list.

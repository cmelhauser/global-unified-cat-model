# Branch, tag, and release structure

Status: active engineering policy for GUCM-H
Date: 2026-08-23
Last updated: 2026-09-22 (`v0.1.1` released; branch protection on `main`
since 2026-09-15)
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot

This document defines the only supported branch, tag, and release structure for
this repository. It is an engineering control. It authorizes no owner decision,
data action, provider terms conclusion, H01 execution, GF5 handoff, or peril
work, and cutting a tag never implies that a research gate has moved.

## Why the previous layout was replaced

Until 2026-08-23 the active development branch was named `v0.0.1`, which is
also the natural release-tag name for version `0.0.1`. Git allows both refs to
exist, but they collide: with a branch and a tag of the same name,
`git rev-parse v0.0.1` resolves to the **tag** while `git checkout v0.0.1`
selects the **branch**, and Git only emits `warning: refname 'v0.0.1' is
ambiguous`. Any URL of the form `/tree/v0.0.1/` becomes ambiguous in the same
way. The repository therefore could not tag its own version, and it carried
zero tags and zero releases.

Branch names now never encode a version. Versions live only in tags.

## Branches

| Branch | Role | Lifetime | Rules |
|---|---|---|---|
| `main` | Stable trunk and the default branch. Every commit is expected to be green and releasable. | Permanent | Tags are cut only here. Never force-push or rewrite history. |
| `develop` | Active development. Ongoing work lands here first. | Permanent | Merged into `main` with `--no-ff`, then fast-forwarded back so both branches share a tip. |
| `feature/*`, `fix/*`, `docs/*`, `chore/*`, `codex/*` | Short-lived topic branches | Delete after merge | Branch from `develop`; PR back into `develop`. |

`main` carries GitHub branch protection (enabled 2026-09-15, enforced for
administrators) that blocks force-pushes and branch deletion. It deliberately
requires neither pull requests nor status checks, because the promote step
pushes a new `--no-ff` merge commit directly to `main`; CI on that merge commit
is still confirmed before tagging (step 4 below).

A release-maintenance branch may be created later as `0.1.x` (no leading `v`)
if a patch must ship without the current `develop` tip. None exists today.

CI runs on pull requests to `main` and `develop`, on pushes to those branches,
and on every `v*` tag. Topic branches (`feature/*`, `fix/*`, and the like) are
validated through their pull requests, not separate push workflows.

## Tags

- Format `vMAJOR.MINOR.PATCH`, matching [Semantic Versioning](https://semver.org),
  with a leading `v` — for example `v0.0.1`.
- **Annotated and immutable.** Create with `git tag -a`; never `git tag -f`, and
  never move or delete a published tag. A mistake is corrected by a new version.
- Cut only from `main`, only when CI is green on the exact commit being tagged.
- The tag name must never equal any branch name.

Pre-release versions use a suffix — `v0.1.0-rc.1` — and are never treated as a
stable reference for citation or archiving.

## Version sources that must move together

A version bump changes all five of these in one commit. The first four are
enforced by [`scripts/check_policy_consistency.py`](../scripts/check_policy_consistency.py),
which fails CI on drift:

1. `pyproject.toml` -> `version`
2. `scripts/_config.py` -> `MODEL_VERSION`
3. `CITATION.cff` -> `version`
4. `.zenodo.json` -> `version`
5. `CHANGELOG.md` -> the `[Unreleased]` section is renamed to the new version
   with its release date, and a fresh empty `[Unreleased]` is opened above it.

## Release procedure

1. Confirm `main` is green in GitHub Actions at the exact commit to be tagged.
2. Run the full local gate: `./scripts/quality_gate.sh`.
3. Bump all five version sources above in a single commit on `develop`.
4. Merge `develop` into `main` with `--no-ff`; confirm CI is green on the merge
   commit itself, not on an ancestor.
5. Tag `main`:

   ```bash
   git tag -a v0.0.1 -m "GUCM-H v0.0.1"
   git push origin v0.0.1
   ```

6. Fast-forward `develop` to `main` so both branches share the tip.
7. Publish the GitHub release from the tag, using that version's `CHANGELOG.md`
   section as the body.

Historical green CI on an older commit is never evidence for a newer one; step 4
requires the merge commit's own run.

## Release artifacts and archiving

`CITATION.cff` and `.zenodo.json` exist so a tagged version can be archived and
cited. The repository is **private** (the owner reaffirmed this on 2026-09-15),
so GitHub releases are visible only to collaborators and no Zenodo deposit or
public citation exists yet. Making the repository public and connecting Zenodo
are owner decisions; neither is implied by cutting a tag or publishing a GitHub
release.

Never attach raw provider data, credentials, caches, or H01 artifacts to a
release. Release assets are limited to source and documentation.

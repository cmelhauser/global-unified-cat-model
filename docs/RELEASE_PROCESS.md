# Branch, tag, and release structure

Status: active engineering policy for GUCM-H
Date: 2026-08-23
Last updated: 2026-10-16 (`v0.1.2` released; `main` requires the two CI
checks; public-release checklist added)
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
| `develop` | Active development. Ongoing work lands here first. | Permanent | Merged into `main` through a pull request with a merge commit (`--no-ff` semantics), then fast-forwarded back so both branches share a tip. |
| `feature/*`, `fix/*`, `docs/*`, `chore/*`, `ci/*`, `codex/*` | Short-lived topic branches | Delete after merge | Branch from `develop`; PR back into `develop`. |

`main` carries GitHub branch protection (enabled 2026-09-15, enforced for
administrators) that blocks force-pushes and branch deletion. Since 2026-10-16
it also requires the two CI jobs (`Python 3.10`, `Python 3.12`) to pass before
a change lands, so the promote step is a pull request from `develop` into
`main` merged with a merge commit (`gh pr merge --merge`), not a direct push.
No review is required, and the branch need not be up to date. CI on the merge
commit is still confirmed before tagging (step 4 below). `develop` blocks
force-pushes and deletion only.

A release-maintenance branch may be created later as `0.1.x` (no leading `v`)
if a patch must ship without the current `develop` tip. None exists today.

CI runs on pull requests to `main` and `develop`, on pushes to those branches,
and on every `v*` tag (a push to `develop` runs only the Python 3.12 job and a Markdown/docs-only change runs only the policy check; see the header of `.github/workflows/tests.yml`). Topic branches (`feature/*`, `fix/*`, and the like) are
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

A version bump changes at least these five in one commit. The first four are
enforced by [`scripts/check_policy_consistency.py`](../scripts/check_policy_consistency.py),
which fails CI on drift (it also pins the `MODEL_VERSION` line itself):

1. `pyproject.toml` -> `version`
2. `scripts/_config.py` -> `MODEL_VERSION`
3. `CITATION.cff` -> `version`
4. `.zenodo.json` -> `version`
5. `CHANGELOG.md` -> the `[Unreleased]` section is renamed to the new version
   with its release date, and a fresh empty `[Unreleased]` is opened above it.

The version string also appears in places the check does not cover, so grep
for the old version and update each hit in the same commit: `aws/gucm_aws/__init__.py`
(`__version__`), the `run_pipeline.py` docstring, the `README.md` title and
badge, the `AGENTS.md` title and version line, `environment.yml`,
`SECURITY.md`, and the two version tests (`tests/test_substrate.py`,
`aws/tests/test_config.py`).

## Release procedure

1. Confirm `develop` is green in GitHub Actions at its current tip.
2. Run the full local gate: `./scripts/quality_gate.sh`.
3. Bump every version source above in a single commit on `develop`.
4. Open a pull request from `develop` into `main` and merge it with a merge
   commit (never squash or rebase, so `develop` stays an ancestor); confirm CI
   is green on the merge commit itself, not on an ancestor.
5. Tag `main`:

   ```bash
   git tag -a vX.Y.Z -m "GUCM-H vX.Y.Z"
   git push origin vX.Y.Z
   ```

6. Fast-forward `develop` to `main` so both branches share the tip.
7. Publish the GitHub release from the tag, using that version's `CHANGELOG.md`
   section as the body.

Historical green CI on an older commit is never evidence for a newer one; step 4
requires the merge commit's own run.

## Release artifacts and archiving

`CITATION.cff` and `.zenodo.json` exist so a tagged version can be archived and
cited. The repository was **private** when this process was written (reaffirmed
2026-09-15) and stays so until the owner decides otherwise (2026-10-16); it is
kept ready for publication. While it is private, GitHub releases are
visible only to collaborators and no Zenodo deposit or public citation exists.
Making the repository public and connecting Zenodo are owner decisions; neither
is implied by cutting a tag or publishing a GitHub release.

Never attach raw provider data, credentials, caches, or H01 artifacts to a
release. Release assets are limited to source and documentation.

## Making the repository public (owner decision, not yet taken)

The repository is kept ready, so publishing is a settings change, not a clean-up.
When the owner decides:

1. Promote `develop` to `main` through the pull-request step above and confirm CI
   on the merge commit. Cut `v0.2.0` first if the release is to be public.
2. Re-run the scan: tracked files and all history for secrets and personal data,
   links, and stale "private" wording. The 2026-10-16 scan found no blocker.
3. Change visibility in the GitHub repository settings. Then turn on private
   vulnerability reporting, secret scanning with push protection, and Dependabot
   alerts, and set "Require approval for first-time contributors" under Actions.
4. If a Zenodo archive is wanted, connect it before cutting the release it will
   archive; `CITATION.cff` and `.zenodo.json` already carry the metadata.
5. Check the visibility of any sibling repository the history names
   (`us-hail-cat-model`), and the accepted history items in the AI memory notes.

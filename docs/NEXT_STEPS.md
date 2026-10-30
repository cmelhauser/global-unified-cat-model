# Next steps

Status: current as of 2026-10-29 (GUCM-H v0.2.0, in development; last tag `v0.1.2`).
This is the one forward-looking list. The authoritative record of what is
authorized is the [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md);
update this file whenever a step below finishes or changes, and date the change.

## Where things stand

| Item | State |
|---|---|
| H01 manifest | Owner-accepted 2026-10-04 after independent review |
| Stage A (code, lock, configuration digest) | Complete; gate 2026-10-05, revisions A.1 to A.5; bound source digest `0be2d5c7…03bd` |
| Stage B (static assets, ledger `1.0.0`) | Complete; gate 2026-10-14 |
| Stage C (dynamic data) | Complete; gate recorded 2026-10-29 (OISST and MERRA-2 verified 2026-10-21, ERA5 winds 2026-10-26). Ledger `1.1.0` frozen 2026-10-26, SHA-256 `ded2f169…a55b`. The owner's acceptance of the gate is pending |
| Stage D (analysis run) | Held until the Stage C gate and the owner's separate go-ahead |
| Repository | Private, kept ready to publish; `develop` carries all work; `main` is promoted from `develop` at the Stage C gate (2026-10-29) |
| Quality | 100% statement and branch coverage on both suites, Pylint 10.00/10, Ruff and mypy clean (`./scripts/quality_gate.sh`) |

## 1. Done: Stage C data and gate

The owner ran every provider request (an AI never uses a credential; the AI's
public OISST fetch on 2026-10-21 is disclosed in the manifest, Stage C gate
disclosure 4). All 15,706 OISST days and all 516 MERRA-2 months were downloaded
and verified on 2026-10-21; the ERA5 winds file (CDS request ID
`696fe795-4113-457e-b06d-6ce9e47267a2`) was saved and verified on 2026-10-26. The
exact values are in the manifest's "Stage C gate record (2026-10-29)".

## 2. Done: ledger `1.1.0` and the gate record

Ledger `1.1.0` was frozen on 2026-10-26 (SHA-256 `ded2f169…a55b`, byte-identical
on a second computation on 2026-10-29; `compare-ledgers` found 0 differences
against `1.0.0`). The AI recorded the Stage C gate on 2026-10-29 with reviewer
disposition `accept`. The owner's acceptance of the gate is the independent check
and is still pending. The check of the ERSST.v6 citations against the journal
pages is still open for the owner; it does not block.

## 3. Next: accept the gate, promote, and prepare v0.2.0

1. The owner accepts the Stage C gate (manifest, "Stage C gate record").
2. Promote `main`: open a pull request `develop` to `main`, merge it with a merge
   commit (never squash or rebase), wait for CI on the merge commit, then
   fast-forward `develop` ([RELEASE_PROCESS.md](RELEASE_PROCESS.md)). The owner
   asked for this to be done the same day; the AI does it.
3. Prepare the v0.2.0 release commit: rename `[Unreleased]` in `CHANGELOG.md`,
   set `date-released` in `CITATION.cff` (now 2026-10-01), and drop the "in
   development" wording from the README and AGENTS titles, `docs/README.md:1`,
   and `docs/AGENT_HANDOFF.md` (title and project snapshot). Check that the
   version named in `docs/ai_instructions.md`, `docs/PLAN.md`,
   `docs/methodology.md`, `docs/RUN_NOTES.md`, `docs/reproduce.md`,
   `docs/ARCHITECTURE.md` and `aws/README.md` still reads correctly (none says
   "in development"; `ai_instructions.md`, `PLAN.md` and `methodology.md` carry
   the version in their titles). The owner tags and decides whether to publish a
   GitHub release; the AI does neither.

## 4. Stage D: the analysis run (separate owner go-ahead)

Not authorized yet. Before the go-ahead the owner decides:

1. Whether an AI may run it (it uses no credential and only reads retained
   files; the reviewer recommends that the AI runs it and the owner reads the run
   record).
2. The results record ID, registered before the run.
3. Who performs the independent review of outputs (the named reviewer is the
   author, a disclosed conflict) and the fallback if the owner wants another party.

The plan binds ledger `1.1.0` and the Stage A source digest (revision A.5,
`0be2d5c7…03bd`); the runner refuses any other code. The frozen set
(`scripts/__init__.py`, `scripts/_config.py`, `scripts/_logging.py`,
`scripts/h01/*.py`) is not edited without an owner-approved Stage A revision.
Revision A.5 (2026-10-26, owner-decided) fixed the one defect the 2026-10-22
source audit found (log times labelled `Z` but in local time) and corrected
stale comments; the dead helpers it listed stay, since removing them would change
the digest again. `main` is promoted at the gate (section 3) and so carries
the A.5 code. No result is a finding until the independent review accepts it.

## 5. Owner decisions that can wait

- **Making the repository public.** A separate owner decision; the checklist is
  in [RELEASE_PROCESS.md](RELEASE_PROCESS.md) ("Making the repository public").
  Until then GitHub's private vulnerability reporting, secret scanning and
  Dependabot alerts stay off, and the issue chooser's security link works only
  after publication.
- **Zenodo.** Enable it before the release it should archive, not after.
- **Peril science.** Blocked until GF5 and a compatible accepted D2 to D7 package
  ([Global Foundation plan](GLOBAL_FOUNDATION_PLAN.md)); nothing here starts it.

## 6. Housekeeping

- Review the Dependabot pull requests when they arrive (monthly, targeting
  `develop`).
- Trim `pyproject.toml` runtime dependencies that nothing imports (`pandas`,
  `pyyaml`, `tqdm`, `requests`, `tenacity`, and `boto3` in the `aws` extra) and
  mirror the change in `environment.yml`; check the lock protocol first.
- Ten dunder methods (`__init__`, `__post_init__` and the like) in the frozen H01
  source and the hash-bound `scripts/gf4a_synthetic_rehearsal.py` have no
  docstring; every module, class and public or private function does. Adding them
  would need another Stage A revision, so they stay.
- `pytest-timeout` is installed but never loaded (`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`);
  load it with `-p pytest_timeout` or drop it.

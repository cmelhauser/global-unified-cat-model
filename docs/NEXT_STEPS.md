# Next steps

Status: current as of 2026-10-26 (GUCM-H v0.2.0, in development; last tag `v0.1.2`).
This is the one forward-looking list. The authoritative record of what is
authorized is the [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md);
update this file whenever a step below finishes or changes, and date the change.

## Where things stand

| Item | State |
|---|---|
| H01 manifest | Owner-accepted 2026-10-04 after independent review |
| Stage A (code, lock, configuration digest) | Complete; gate 2026-10-05, revisions A.1 to A.5; bound source digest `0be2d5c7…03bd` |
| Stage B (static assets, ledger `1.0.0`) | Complete; gate 2026-10-14 |
| Stage C (dynamic data) | Authorized 2026-10-14. All 15,706 OISST days and all 516 MERRA-2 months are retained and verified (2026-10-21). Only the ERA5 winds are outstanding: the owner submitted the request on 2026-10-26 (CDS request ID `696fe795-4113-457e-b06d-6ce9e47267a2`, status Running); the era5 folder is empty until it completes |
| Stage D (analysis run) | Held until the Stage C gate and the owner's separate go-ahead |
| Repository | Private, kept ready to publish; `develop` carries all work, `main` is at `78e5b2e` (the 2026-10-15 promote, after the A.4 merge) |
| Quality | 100% statement and branch coverage on both suites, Pylint 10.00/10, Ruff and mypy clean (`./scripts/quality_gate.sh`) |

## 1. Stage C: owner downloads

The owner runs every provider request; an AI never uses a credential (the AI's
public OISST fetch on 2026-10-21 is disclosed in the manifest, Stage C gate
disclosure 4).

1. Done 2026-10-21: OISST (public, no credential), from the repository root:
   `scripts/h01_stage_c_fetch.sh open /Volumes/WD/gucm-h01/stage-c-oisst.list 4`
2. Done 2026-10-21: MERRA-2 (about 578 GB; reads `EARTH_DATA_TOKEN` from the
   owner's environment), in a separate terminal:
   `(set -a; source .env; set +a; scripts/h01_stage_c_fetch.sh earthdata /Volumes/WD/gucm-h01/stage-c-merra2.list 4)`
3. Open: ERA5 winds through the CDS form (submitted 2026-10-26, running, request
   ID `696fe795-4113-457e-b06d-6ce9e47267a2`): check "Show API request" against
   `era5-winds-request-v1` (payload SHA-256 `35b05b1a…1c20`; the manifest's
   Stage C section lists every field), submit it, and send the AI the request ID,
   the submitted and completed times (UTC), and the file path. A refusal as too
   large is a stop: a split is a new payload and new records first.
4. Open, optional: sign out of the CDS session in the built-in browser pane.

The two first-file samples (OISST `19820101`, MERRA-2 `198201`) were fetched
and recorded on 2026-10-14, before the fetch log existed. `verify` keeps an
existing record and only re-checks the file's hash, so it needed neither a log
line nor a new fetch; both were fetched again anyway on 2026-10-21 (OISST by the
AI at the owner's request, MERRA-2 by the owner) with identical sizes, and the
records keep their 2026-10-14 download times. Two MERRA-2 months (`198504`,
`200712`) failed in the first run and were fetched on the same rerun. Both
fetches are complete (OISST 15,706 of 15,706 logged; MERRA-2 516 of 516);
OISST verification finished on 2026-10-21 (15,705 records written, 1 already
present) and so did MERRA-2 (515 written, 1 already present, 0 missing).

## 2. Stage C: AI verification and gate (ERA5 remaining)

OISST and MERRA-2 verification is done (2026-10-21). Once the owner has saved
the ERA5 file and sent the job details:

1. `python -m scripts.h01_stage_c verify oisst LOG` and `verify merra2 LOG`:
   done 2026-10-21. Remaining: `verify-era5 FILE --submitted … --completed …
   --request-id …`.
2. Checks: `expver` 0001 for ERA5 (open). Found for the others and recorded at
   the gate: the OISST `ice` field is finite only where above 0 across 61 sampled
   days, and the same two MERRA-2 `valid_range` reader warnings appear in 24 of
   24 sampled months (known).
3. `python -m scripts.h01_stage_c plan OUT`, then freeze ledger `1.1.0` with
   `python -m scripts.h01.runner --stage-c PLAN` and run
   `compare-ledgers` against `1.0.0`.
4. Fill the `‹pending›` fields of the "Stage C gate record — draft" in the
   manifest and record the gate: close L-OI-02, L-E5-02, L-OI-04 and
   L-RONI-01/ERSST.v6, and state the disclosures. The AI then stops.

## 3. At the Stage C gate: promote and prepare v0.2.0

1. Promote `main`: open a pull request `develop` to `main`, merge it with a merge
   commit (never squash or rebase), wait for CI on the merge commit, then
   fast-forward `develop` ([RELEASE_PROCESS.md](RELEASE_PROCESS.md)).
2. Prepare the v0.2.0 release commit: rename `[Unreleased]` in `CHANGELOG.md`,
   set `date-released` in `CITATION.cff` (now 2026-10-01), and drop the "in
   development" wording from the README and AGENTS titles, `docs/README.md:1`,
   and `docs/AGENT_HANDOFF.md` (title and project snapshot). Check that the
   version named in `docs/ai_instructions.md`, `docs/PLAN.md`,
   `docs/methodology.md`, `docs/RUN_NOTES.md`, `docs/reproduce.md`,
   `docs/ARCHITECTURE.md` and `aws/README.md` still reads correctly (none says
   "in development"; `ai_instructions.md`, `PLAN.md` and `methodology.md` carry
   the version in their titles). The owner decides when to tag and whether
   to publish a GitHub release; the AI does neither.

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
the digest again. `main` still holds the A.4 code until the promotion in
section 3. No result is a finding until the independent review accepts it.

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

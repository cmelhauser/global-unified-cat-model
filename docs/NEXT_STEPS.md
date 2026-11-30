# Next steps

Status: current as of 2026-11-30 (GUCM-H v0.2.0, tagged 2026-11-04).
This is the one forward-looking list. The authoritative record of what is
authorized is the [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md);
update this file whenever a step below finishes or changes, and date the change.

## Where things stand

| Item | State |
|---|---|
| H01 manifest | Owner-accepted 2026-10-04 after independent review |
| Stage A (code, lock, configuration digest) | Complete; gate 2026-10-05, revisions A.1 to A.5; bound source digest `0be2d5c7…03bd` |
| Stage B (static assets, ledger `1.0.0`) | Complete; gate 2026-10-14 |
| Stage C (dynamic data) | Complete; gate recorded 2026-10-29 (OISST and MERRA-2 verified 2026-10-21, ERA5 winds 2026-10-26). Ledger `1.1.0` frozen 2026-10-26, SHA-256 `ded2f169…a55b`. The owner accepted the gate on 2026-10-31 |
| Stage C evidence (revision C.1) | Closed unfinished 2026-11-30, when the owner erased the WD drive |
| H01 data | **None retained.** WD drive erased by the owner 2026-11-30; retention location withdrawn; all Stage B and C data to be downloaded again (section 4) |
| Stage D (analysis run) | Decisions made 2026-11-04; held until the data are downloaded and verified again and the owner gives the go-ahead |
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
disposition `accept`. The owner accepted the gate on 2026-10-31. The check of the ERSST.v6 citations against the journal
pages is still open for the owner; it does not block.

## 3. Done: v0.2.0

The owner accepted the Stage C gate (2026-10-31), `main` was promoted (`961c624`),
and the owner tagged `v0.2.0` on it on 2026-11-04; the GitHub release is
published. `CHANGELOG.md` and `CITATION.cff` keep 2026-10-31, the date of the
release commit the tag points to; a tag is never moved.

## 4. Now: download the H01 data again (owner)

On 2026-11-30 the owner erased the WD drive before reformatting this computer.
Every retained H01 file, record and ledger went with it, and the retention
location `/Volumes/WD/gucm-h01/` is withdrawn. Revision C.1 (the rebuild after
the 2026-11-04 deletion) closed unfinished. All Stage B and Stage C data are
marked to be downloaded again (manifest, "WD drive erased; H01 data to be
downloaded again").

1. **Owner:** choose a new retention location and re-secure it: encrypted,
   ownership enabled, folder mode `700`, room for about 1 TB. The AI then re-runs
   the section 4 retention check (read-only).
2. AI: point `APPROVED_ROOT` in `scripts/h01_stage_c.py` at the new location
   (outside the frozen set), write the request records, and write the fetch lists.
3. **Owner:** download the 3 Stage B files and the Stage C data again: 15,706
   OISST days (public), 516 MERRA-2 months (Earthdata) and the ERA5 winds file
   (CDS).
4. AI: verify and record every file, then rebuild ledgers `1.0.0` and `1.1.0`
   with their recorded identities. They must equal `ed13a38b…99b3` and
   `ded2f169…a55b`. On a mismatch the AI stops, reports which files differ and
   writes nothing new to a gate; a new ledger version goes to the owner.
5. AI: record the re-download; owner: accept it.

## 5. Stage D: the analysis run (separate owner go-ahead)

Not authorized yet. The owner decided on 2026-11-04: the AI runs it, the results
record ID is `h01-results-v1`, and a panel of separate AI agents reviews the
outputs (manifest, "Owner decisions for Stage D"). The go-ahead follows the
re-download (section 4).

The plan binds ledger `1.1.0` and the Stage A source digest (revision A.5,
`0be2d5c7…03bd`); the runner refuses any other code. The frozen set
(`scripts/__init__.py`, `scripts/_config.py`, `scripts/_logging.py`,
`scripts/h01/*.py`) is not edited without an owner-approved Stage A revision.
Revision A.5 (2026-10-26, owner-decided) fixed the one defect the 2026-10-22
source audit found (log times labelled `Z` but in local time) and corrected
stale comments; the dead helpers it listed stay, since removing them would change
the digest again. `main` is promoted at the gate (section 3) and so carries
the A.5 code. No result is a finding until the independent review accepts it.

## 6. Owner decisions that can wait

- **Making the repository public.** A separate owner decision; the checklist is
  in [RELEASE_PROCESS.md](RELEASE_PROCESS.md) ("Making the repository public").
  Until then GitHub's private vulnerability reporting, secret scanning and
  Dependabot alerts stay off, and the issue chooser's security link works only
  after publication.
- **Zenodo.** Enable it before the release it should archive, not after.
- **Peril science.** Blocked until GF5 and a compatible accepted D2 to D7 package
  ([Global Foundation plan](GLOBAL_FOUNDATION_PLAN.md)); nothing here starts it.

## 7. Housekeeping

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

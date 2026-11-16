# Next steps

Status: current as of 2026-11-15 (GUCM-H v0.2.0, tagged 2026-11-04).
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
| Stage C evidence (revision C.1) | Being rebuilt after the 2026-11-04 deletion (section 4); ledger `1.0.0` rebuilt byte-identical 2026-11-15; all 516 MERRA-2 records rebuilt 2026-11-16; OISST waits on the owner's fetch of the missing days |
| Stage D (analysis run) | Decisions made 2026-11-04; held until C.1 closes and the owner's separate go-ahead |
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

## 4. Now: Stage C revision C.1, the evidence rebuild

On 2026-11-04 the records, ledgers, fetch lists and logs on the retention volume
were deleted on purpose, along with 78 OISST month folders (2 372 days), which
were not meant to go. The owner chose on 2026-11-15 to rebuild from the retained
files and re-download the missing days. Details are in the manifest's "Stage C
revision C.1" record.

1. Done 2026-11-15: request records, the Stage B records, ledger `1.0.0`
   (byte-identical, `ed13a38b…99b3`), and `era5-winds-v1`. Done 2026-11-16:
   all 516 MERRA-2 records (`verify merra2 --mtime-if-unlogged`).
2. **Owner:** fetch the missing OISST days (public, no credential):
   `scripts/h01_stage_c_fetch.sh open /Volumes/WD/gucm-h01/stage-c-oisst-missing.list 4`.
3. AI: `verify oisst /Volumes/WD/gucm-h01/stage-c-oisst-missing.list.log
   --mtime-if-unlogged`, then recompute ledger `1.1.0` (`1.1.0`, `2026-10-26`)
   and compare it with `ded2f169…a55b`. If it matches, the gate bindings stand;
   if not, the AI stops, reports which days differ, and writes nothing new to
   the gate (owner's choice, 2026-11-15).
4. AI: complete the C.1 record; owner: accept it.

## 5. Stage D: the analysis run (separate owner go-ahead)

Not authorized yet. The owner decided on 2026-11-04: the AI runs it, the results
record ID is `h01-results-v1`, and a panel of separate AI agents reviews the
outputs (manifest, "Owner decisions for Stage D"). The go-ahead follows C.1.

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

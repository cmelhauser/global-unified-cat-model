# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog, and this project adheres to Semantic Versioning.

## [Unreleased]

### Removed

- **H01 retained data (2026-11-30).** The owner erased the WD drive. `/Volumes/WD/gucm-h01/` is withdrawn as the H01 retention location, revision C.1 closed unfinished, and every Stage B and Stage C asset is marked to be downloaded again. The gate records stand as history, and the re-download must reproduce ledgers `1.0.0` and `1.1.0` (manifest, "WD drive erased").

### Added

- **`verify KIND [LOG] --mtime-if-unlogged`** in `scripts/h01_stage_c.py`: a retained file whose fetch-log line is lost takes its modification time as both `as_of_utc` times, and its record says so. It is used by Stage C revision C.1, the rebuild of the records and ledgers deleted from the retention volume on 2026-11-04 (ledger `1.0.0` rebuilt byte-identical on 2026-11-15). Outside the bound H01 source set; the source digest is unchanged.

### Changed

- **Owner decisions for Stage D recorded (2026-11-04)**: the AI runs it, results record `h01-results-v1`, and a panel of separate AI agents reviews the outputs. The go-ahead stays a separate owner act.

- **v0.2.0 tagged (2026-11-04).** The owner tagged `v0.2.0` on the release commit (`961c624`, dated 2026-10-31); status text now names `v0.2.0` as the current release and `0.1.2` as no longer supported.

## [0.2.0] - 2026-10-31

### Changed

- **Stage C gate accepted (2026-10-31).** The owner accepted the gate recorded on 2026-10-29. CI actions were updated (`actions/checkout` 7.0.1, `astral-sh/setup-uv` 10.3.2, `actions/setup-python` 7.1.0); Dependabot no longer proposes Ruff or mypy, which follow the environment lock.
- **Stage C gate recorded (2026-10-29).** All 15,706 OISST days, all 516 MERRA-2 months and the ERA5 winds file (CDS request ID `696fe795-4113-457e-b06d-6ce9e47267a2`) are retained and verified; ledger `1.1.0` is frozen (SHA-256 `ded2f169…a55b`, dated 2026-10-26, byte-identical on a second computation, `compare-ledgers` 0 differences against `1.0.0`). The gate binds Stage A revision A.5 (source digest `0be2d5c7…03bd`). The AI recorded it with reviewer disposition `accept`; the owner's acceptance is pending and Stage D stays held. Documents refreshed to match.
- **Stage A gate revision A.5 (2026-10-26).** `scripts/_logging.py` now formats log times in UTC (they carried a `Z` but showed local time; asset-record timestamps were never affected), with a test, and stale comments in the bound H01 source were corrected. No analysis, configuration, or ledger code changed. The Stage A source digest is now `0be2d5c7…03bd` (A.4 was `0234c0d9…cc55`); a Stage D plan binds the A.5 digest.
- **Stage C progress (2026-10-21).** The owner downloaded all 15,706 OISST days
  and all 516 MERRA-2 months, and the AI verified them (15,705 + 1 and 515 + 1
  records written). The sample days were re-fetched without need. The ERA5 winds
  file is outstanding, ledger `1.1.0` is not frozen, and the Stage C gate is not
  recorded.
- **Staleness pass (2026-10-22).** `AGENTS.md`, the README, `CONTRIBUTING.md`,
  the Stage C module and test docstrings, test section headers, the PR template,
  the CI workflow comment and the AWS stub docstring were brought in line with
  the current state. The policy check now requires `docs/README.md` and
  `docs/NEXT_STEPS.md`, and the dead Ruff configuration was removed.
- **`docs/NEXT_STEPS.md` (2026-10-20)** is the single forward-looking list (Stage C downloads, verification and gate, promotion, v0.2.0 preparation, Stage D decisions, deferred owner decisions, housekeeping). The README, the documentation index, `AGENTS.md` and `docs/ai_instructions.md` link to it and ask agents to keep it current.
- **CI spend trimmed.** A push to `develop` now runs the Python 3.12 job only. The Python 3.10 job still runs on every pull request, on `main` and on tags, so the oldest supported version is checked before `develop` is promoted to `main`.
- **Quality and staleness pass (2026-10-18).** The quality gate now has nine
  steps: Pylint must score 10.00/10 on source and tests (`scripts/run_pylint.sh`,
  configured in `[tool.pylint]` in `pyproject.toml`, pinned to `4.1.3` in the
  `dev` extra, run by `scripts/quality_gate.sh` from a helper environment so the
  locked environment is unchanged, and by a new CI step). The entry points and
  test helpers that lacked docstrings have them. The frozen H01 source set was
  not edited; its Pylint checks pass through the configuration alone. Status
  text that had fallen behind (README, AGENTS.md, the agent handoff, operating
  model and instructions, the decision register and the planning, architecture,
  methodology, data-availability and reproduction documents) now describes the
  staged execution under the accepted manifest: Stages A and B complete, Stage C
  in progress, Stage D held. Dated governance records keep their text and carry
  an "as of" qualifier or a dated update line. Coverage is 100% (statement and
  branch) on both suites.
- The copyright holder in `LICENSE` now reads "Christopher Melhauser (GitHub: cmelhauser)", the same name in every repository. The MIT terms are unchanged.
- **Public-readiness pass (2026-10-16).** The owner decided the repository
  stays private but ready to publish. A scan of every commit up to that day, the
  four tags, and the tracked files found no secret, no new personal data, and no
  provider data, and an independent content audit found no blocker.
  `SECURITY.md` now lists `0.2.x` as supported and names GitHub private
  vulnerability reporting as the preferred channel once the repository is
  public; the two "remains private" statements in `README.md` and `AGENTS.md`
  say it stays private and ready; `README.md` gains a data-source and
  non-affiliation paragraph; the AI-collaboration statement now also names
  Claude Sonnet 5 and 5.5 and the Cursor coding assistant, which appear in the
  commit trailers; the CI actions are pinned to commit SHAs; Dependabot covers
  the actions and the pinned developer tools, targeting `develop`; the issue
  chooser has no blank issue and points security reports to the private channel.
  `develop` blocks force-push and deletion, as `main` does, and `main` now also
  requires the two CI jobs, so promotion is a pull request merged with a merge
  commit. `docs/RELEASE_PROCESS.md` lists the steps for making the repository
  public.
- **Stage A gate revision A.4 (2026-10-15).** The package version moves to
  `0.2.0` in `pyproject.toml`, `scripts/_config.py` (`MODEL_VERSION`),
  `CITATION.cff`, `.zenodo.json`, and `aws/gucm_aws`, before Stage D, because
  `scripts/_config.py` is part of the bound H01 source set and a bump after the
  run would make the tagged code differ from the code that ran. The tag
  `v0.2.0`, the changelog rename, and `date-released` follow the Stage C gate.
  The Stage A source digest is now `0234c0d9…cc55`.
- **Relicensed under the MIT License (2026-10-14).** The repository's original
  code and documentation move from The Unlicense to the MIT License, copyright
  (c) 2026 Christopher Melhauser. `LICENSE`, `AUTHORS.md`, `CITATION.cff`,
  `.zenodo.json`, the `pyproject.toml` classifier, the README badge and
  section, `CONTRIBUTING.md`, `AGENTS.md`, `docs/ai_instructions.md`, and the
  policy-consistency expectations are updated. Reuse now must keep the
  copyright and permission notice; crediting the identities in publications
  stays a request. Upstream data licences and terms are unchanged, and earlier
  changelog entries stay as written. Copies already received under The
  Unlicense are not affected by this change.
- **Stage C tools hardened (2026-10-14).** After an independent review and
  before any download, the fetch script refuses empty or non-NetCDF replies,
  sends the token only to the Earthdata host through a pipe, and sets
  timeouts; `verify` uses the latest log line of a refetched file and does
  not re-read recorded files; `compare-ledgers` checks ledger `1.1.0` against
  `1.0.0`. The owner's one-file checks passed and both sample files are
  recorded.
- **Stage A gate revision A.3 (2026-10-14).** Ledger `1.1.0` freezes the OISST
  support as well (owner decision O1): `freeze_stage_c_ledger`, `--stage-c`,
  and a Stage D that requires a three-path ledger and checks its OISST files
  and support against it. `scripts/h01_stage_c.py` verifies the retained files
  and records them; the fetch script logs download times. Review: no critical
  finding. The Stage A source digest is now `6bf6e452…f470`.
- **H01 Stage C authorized (2026-10-14) and prepared.** The AI wrote 16 223
  request records (every OISST day, every MERRA-2 month, and the ERA5 wind
  request) before any request, plus `scripts/h01_stage_c.py` and the owner's
  fetch script `scripts/h01_stage_c_fetch.sh`. The owner runs the downloads;
  no AI made a provider request.
- **H01 Stage B complete (2026-10-14).** The ERA5 job details were read from
  the owner's signed-in CDS page, read-only: request `30b90352-…6ce9`, run
  17:11:51Z to 17:12:14Z, with parameters equal to `era5-invariants-request-v1`.
  `era5-invariants-v1` is written and verified, and ledger `1.0.0` is frozen
  for the ERA5 and MERRA-2 paths (SHA-256 `ed13a38b…99b3`, 686 235 and 136 938
  water cells). A second computation reproduced the preview. The gate is
  recorded and reviewer-accepted. Stage C stays held for the owner's go-ahead.
- **CI trimmed (2026-10-13).** The workflow had a lint job and a three-version
  test matrix, about 25 runner-minutes per push, nearly all of it the unit
  tests under coverage tracing. It is now one two-version matrix job:
  - Python 3.12 runs the policy check, Ruff, mypy, the 100% coverage gates, and
    the dry-runs; Python 3.10, the oldest supported version, runs the same
    tests without coverage. Python 3.11 is dropped from CI: it lies between two
    versions that pass. No job waits on another.
  - A push or pull request that changes only Markdown or `docs/` runs the
    policy check and skips installs and tests; `main` and tags always run
    everything. The local quality gate is unchanged.
  - Python 3.10 runs its tests on two `pytest-xdist` workers, installed in CI
    only so the development lock and its digest stay untouched. That cut its job from about 6 to 4
    minutes. Under coverage the same setting was
    slower (9.4 against 5.5 minutes), so the 3.12 job does not use it.

### Added

- **H01 Stage A complete (2026-10-05).** The `scripts/h01/` analysis package:
  - geometry, support, readers, temporal, transforms, inference, regime,
    classify, records, ledger, pipeline, and the Stage D runner;
  - about 7 100 lines of code with about 10 700 lines of synthetic tests,
    1 421 tests, at 100% statement and branch coverage;
  - built and reviewed adversarially by orchestrated agents: six module
    reviews, three integration review rounds, and a final review that
    converged with no confirmed critical or major finding.

  The gate record at the end of the manifest binds code revision `61e0b7f`,
  lock `65d50807…1d05`, configuration digest `606a9c0d…dfef`, the vertex
  table, and peak memory (about 166 MiB traced, under 0.51 GiB resident, on
  production grids). It lists owner decisions O1--O6 for before Stage D. No
  provider data was touched.
- **H01 Stage B authorized (2026-10-05); complete 2026-10-14.** Request records
  were written to the retention location before submission. The owner then
  downloaded the ERA5 static fields, the MERRA-2 constants file and the CPC
  RONI table, and all three are hashed, verified, and retained read-only. The
  RONI and MERRA-2 asset records are written. An adversarial pre-freeze
  review checked the files and the ledger preview: one blocking item, the
  ERA5 response timestamp, is resolved by using the CDS job times. The
  ledger identity `1.0.0` (2026-10-11) and the O1 amendment were recorded:
  the OISST support is frozen at the Stage C gate. The ERA5 record, the
  freeze, and the gate followed on 2026-10-14 (see Changed).
- **Stage A gate revision A.2 (2026-10-12).** Owner decision O6: a Stage D
  run refuses to start unless the running H01 sources match the digest bound
  at the gate. `StageDPlan` has a new `source_sha256` field, checked before
  any path or file is read and again after the identity is built. Owner
  decisions O2--O5 were confirmed as the reviewer recommended, so O1--O6 are
  all decided. The manifest also holds drafts of the Stage B gate text and
  the Stage C plan; neither is a gate and nothing was requested.
- Stage A gate revision A.1: a reader for CPC's RONI HTML table, after
  adversarial review. On a format copy, `H01-T-RONI-PHASE-v1` matches CPC's
  published episode classes for all 920 seasons, which settles the `≥`
  threshold. It binds code `1fb0163`; the configuration digest is unchanged.

- H01 Stage A environment (2026-10-04, authorized by the manifest acceptance).
  A new macOS ARM64 explicit lock, SHA-256 `65d50807…1d05`, 128 packages. It
  adds netCDF4 `1.7.4`, ecCodes and `python-eccodes` `2.49.0`, and shapely
  `2.1.2`, re-resolved latest-compatible with Python unchanged at `3.12.14`.
  - It reproduces identically from the lock, passes the full gate, reproduces
    the GF4-A control digest byte-identically, and keeps both seed test vectors.
  - A new `h01` optional dependency group.
  - CI installs the system ecCodes library with `apt`, because the pip
    `eccodeslib` wheels skip Python 3.10, and then installs `.[dev,h01]`.
  - `cfgrib` was left out: GRIB is read directly with ecCodes so that each
    message's `expver` key can be checked.
- `scripts/h01/config.py`: the frozen H01 configuration (every
  manifest-frozen value) with its configuration digest and seed-table
  verification. It adds coastline-checked exclusion polygons for the Red Sea,
  Persian Gulf, Black Sea/Marmara/Azov, and Bay of Biscay; earth radius and g0
  go in `scripts/_config.py`.

### Fixed

- `scripts/quality_gate.sh` used a git-ignored repository `.venv` (Homebrew
  Python) ahead of the active environment. Local gate runs therefore did not
  test the locked `gucm` environment. It now uses an active conda/micromamba
  environment first and prints the interpreter it chose. The 2026-10-04 lock
  record is corrected accordingly.

### Added and changed (earlier entries)

- Drafted documentary lineage evidence for H01 arrows `L-OI-01`, `L-E5-01`, and
  `L-M2-01` in [manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) section 2, from
  public provider documentation and papers only. The evidence covers:
  - OISST input streams, bias adjustment, and sea-ice proxy rules by period,
    and its v2.1/v2.1a/v2.1b branches;
  - ERA5 final versus ERA5T `expver`, the ERA5.1 scope, production splices,
    and its HadISST2/OSTIA boundary;
  - MERRA-2 streams, reprocessed `401` months, and its prescribed SST.
- Proposed a `dependent` OISST ↔ MERRA-2 verdict for 1982-01 -- 2006-03.
  MERRA-2's prescribed SST in that span was NOAA OISST itself. OISST ↔ ERA5
  stays `unproven`, with a documented partial overlap.
- Proposed transform IDs `H01-T-OISST-D2M-v1` and `H01-T-SHEAR-v1` for arrows
  `L-OI-03`, `L-E5-03`, and `L-M2-02`. The ERA5 path needs a declared
  below-ground rule, because ERA5 extrapolates below-surface values instead of
  masking them.
- Proposed an execution seed scope in manifest section 4: 64 per-stratum
  PCG64 seeds (basin × season × outer fold), each derived from its stratum
  label by SHA-256, with a table digest and a test vector.

All four items need owner confirmation and independent review, and none
authorizes execution.
- On 2026-10-02 the owner confirmed the seed scope, the transform IDs, and the
  `dependent` verdict, and asked the independent reviewer to assess how much
  the MERRA-2 path contributes in the dependent span.
- The land-path divides passed a coastline check against Natural Earth 1:10m
  land (v5.1.1, held outside the repository), after one vertex was added to
  each divide. The 2026-10-01 vertices had crossed about 0.005° of the Bay of
  Panama and about 0.1° of Bandon Bay.
- Recorded the H01 source-support rows and membership rules in manifest
  section 3 (2026-10-03). The owner delegated these non-owner-only ledger
  decisions to the AI contributor. They comprise:
  - per-path native grids, calendars, variables, and missing semantics;
  - static water definitions: OISST defined `sst`, ERA5 `land_sea_mask` <
    0.5, MERRA-2 `FROCEAN` ≥ 0.5;
  - a 1000 m surface-height guard for both reanalyses, which closes the ERA5
    below-ground-extrapolation gap;
  - removal of inland or isolated water components under 100 000 km² inside
    basin polygons (Lake Victoria is about 69 000 km²);
  - fractional-overlap weights with antimeridian splitting and an
    invalid-in-denominator coverage rule.

  The two reanalysis static-field assets join the owner's terms-row asset
  lists. These records await independent review.
- Drafted the OISST, ERA5, and MERRA-2 terms rows in manifest section 1 from
  public documentation, with owner-only fields marked. The drafts cover:
  - asset rules: 15 706 final OISST daily files; 516 MERRA-2 monthly
    granules with `401` reprocessed months;
  - unsubmitted ERA5 request payloads;
  - final-vintage rules;
  - licence evidence: CC-BY 4.0 on the CDS pages, and the NCEI CDR Use
    Agreement;
  - verbatim citations.

  They flag that 516 full MERRA-2 granules (about 620 GB) exceed the recorded
  250 GiB storage envelope; the owner must choose a provider-side subset or an
  envelope change.
- Recorded the owner's 2026-10-03 entries in the terms rows:
  - OISST: v2.1, v2.1a, and v2.1b accepted as one product line; the Use
    Agreement and attribution confirmed;
  - ERA5: the CC-BY 4.0 licence reviewed;
  - MERRA-2: H01-only use, private five-year retention, and no
    redistribution, as for the others;
  - the Earthdata account created 2026-10-03.

  The owner chose to keep full MERRA-2 granules on the WD drive, so the
  storage cap rises from 250 GiB to 1 TB. A 2026-10-03 re-check found the WD
  volume unencrypted, with ownership disabled and the H01 directory missing.
  The retention box was reopened. The owner then re-enabled encryption and
  ownership and recreated `/Volumes/WD/gucm-h01/`. A read-only re-verification
  the same day passed (`FileVault: Yes`, `Owners: Enabled`, empty, mode `700`,
  `melhauserc:staff`), so the box is checked again. One owner-only item
  remains: the Decision 0011 terms details.
- Recorded the Decision 0011 Earthdata evidence (2026-10-03): account holder
  Christopher Melhauser; ESDIS Earthdata Login Guidelines v1.2, accepted
  2026-10-03; no stated restrictions; no conflict with the H01 use intent.
  This closes the Decision 0011 exception. Also recorded the reviewer's
  acceptance of the review plan; the review itself is not yet performed.
- Independent review round 1 (2026-10-03) recorded in the manifest. Overall
  disposition `revise`. Owner decisions:
  - **R1:** the null and p-value calibration for BY, which the manifest never
    defined (proposed: a season-year block permutation);
  - **R2:** `P6-a` deviates from GF3 protocol step 5 (Decision 0005), so a
    scoped deviation is recommended;
  - **R5:** a staged execution plan (A code with a new NetCDF/GRIB environment
    lock, B owner-run static fields with the ledger freeze, C owner-run data,
    D analysis), because no H01 analysis code or readers exist.

  Resolved under delegation:
  - **R3:** a centroid tie-break for cell centres on shared basin edges;
  - **R4:** the transform mapping, the vacuous spatial-transfer condition, the
    coverage and eligibility link, and a superseded-table note;
  - **R6:** execution-time fields assigned to stages.

  Resource bounds were drafted, and the MERRA-2 question was answered: keep
  the path and flag T1 through 2006-03.
- Owner decisions on round 1 (2026-10-03):
  - **R1 adopted:** the `H01-NULL-BLOCKPERM-v1` block-permutation null feeds
    BY. It has its own 64-seed stream with a table digest and a test vector.
  - **R2 option (b):** a downgrade-only regime sensitivity using NOAA CPC's
    **Relative ONI** (ERSST.v6, 1991--2020 base), which CPC has used
    officially since NWS PIS 26-05, in preference to ONI. It replaces
    `P6-a`. It adds a fourth source, three lineage arrows, and an
    `ENP`/`SP` circularity flag.
  - **R5 accepted.**

  Review round 2 accepts, conditional on the owner confirming the RONI
  specifics and the RONI terms row. The owner confirmed the RONI specifics on
  2026-10-03; the terms row remains.
- Filled two of the RONI terms row's *to verify* items from official pages
  (2026-10-04):
  - the NWS public-domain disclaimer;
  - the ERSST v6 citations, J. Climate 38(4), doi:10.1175/JCLI-D-23-0707.1
    and doi:10.1175/JCLI-D-24-0185.1.

  The owner confirmed the RONI terms row on 2026-10-04, and review round 2
  accepted the manifest.
- **The owner accepted the exact H01 execution manifest (section 5) on
  2026-10-04.** The acceptance binds commit `0a47a02`, manifest SHA-256
  `40787248…f6c`, and lifts the hard pre-execution hold for **Stage A only**:
  - analysis code tested on synthetic fixtures;
  - a new environment lock with NetCDF/GRIB readers;
  - the configuration digest.

  Stages B--D (owner-run static fields, owner-run data, analysis) each need
  their gate recorded and the owner's go-ahead. An AI agent never uses a
  credential.

## [0.1.2] - 2026-10-01

### Added

- Recorded the owner's 2026-09-22 statistical pre-registration selections in
  [manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) section 3 and the
  [owner review ledger](docs/GF4_DP_01_H01_OWNER_REVIEW.md): inner split,
  season-year block unit and complete-season eligibility, effective-support
  rule, resampling and interval method, a 128-test primary multiplicity family
  under Benjamini--Yekutieli at `q = 0.05`, climate regimes out of scope, and
  the stability and result-class criteria. The selections are an owner decision
  only; they are not independently reviewed and authorize no execution.
- Help text for `run_pipeline.py --from/--only`, an argument parser for
  `scripts/check_policy_consistency.py`, and `-h`/`--help` usage for
  `scripts/quality_gate.sh` and `scripts/setup_git_remotes.sh`, which now also
  reject unknown arguments. Previously `setup_git_remotes.sh --help` replaced
  the `origin` remote. New tests require help text on every Python CLI option.
- Recorded the H01 basin/ocean-mask selection (owner choice 3) in
  [manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) section 3 and the
  [owner review ledger](docs/GF4_DP_01_H01_OWNER_REVIEW.md). On 2026-10-01 the
  owner delegated the pick to the AI contributor and adopted it:
  - repository-declared WGS84 basins `NA`, `ENP`, `WNP`, `NI`, `SI`, `SP`,
    `SA`, and `MED`, capped at 40° (`MED` to 46°N);
  - marginal seas out, and `SEP` named unsupported;
  - land-path NA/ENP and NI/WNP divides;
  - EPSG:4326 conventions with analytic spherical cell area;
  - per-path native validity with a cross-path coverage diagnostic;
  - any-ice exclusion, and the error field as a diagnostic only;
  - design-lock operator order with transforms fitted after the basin
    summary.

  The 2026-09-20 draft geometry is corrected, not adopted as written. Its
  NA/ENP divide crossed water, `NA` and `MED` overlapped, the northern Gulf of
  Guinea fell in no basin, and the 100°E meridian split the Gulf of Thailand.
  The selection is not independently reviewed, and it authorizes no execution.

### Changed

- Superseded the 2026-08-25 documentation review with a 2026-09-29 review of
  all tracked Markdown, agent files, CLI help, code comments, and coverage; see
  [`docs/DOCUMENTATION_REVIEW.md`](docs/DOCUMENTATION_REVIEW.md) for the
  corrections. It changes no decision or authorization.
- Aligned every "next step" statement with the three owner-only items, and
  aligned `AGENTS.md`, `CONTRIBUTING.md`, `docs/GIT_REMOTES.md`, and
  `docs/ai_instructions.md` with the promote-only route to `main`.
- Registered both H01 option sets as required files in the policy checker.
- Corrected the Benjamini--Yekutieli harmonic factor quoted in the
  pre-registration option set (about 5.4 at 128 tests, not 5.8); no selection
  changes.
- Recorded that the selected resampling method makes a deterministic seed scope
  mandatory before H01 execution; the generator is recorded and the per-stratum
  seeds are not. The synthetic GF4-A rehearsal binding is unaffected.
- Reduced the owner-only item lists in `README.md`, `AGENTS.md`, and
  [`docs/AGENT_HANDOFF.md`](docs/AGENT_HANDOFF.md) from four items to three:
  the Earthdata account/terms evidence, the source terms rows, and the basin
  and ocean-mask selection. After the 2026-10-01 selection, two remain.
- Added Claude Opus 5.5 to the composite `theonlymuffinbot` model-provenance
  statement in every attribution entry point (`README.md`, `AGENTS.md`,
  `AUTHORS.md`, `CITATION.cff`, `.zenodo.json`, and the manuscript, handoff,
  operating-model, and AI-instruction docs).

- Released `v0.1.2`, a documentation-and-tooling engineering release that
  carries the owner's recorded H01 statistical pre-registration and
  basin/ocean-mask selection, the 2026-09-29 staleness review, and the CLI-help
  fixes. No research gate moved, and no terms, data, or execution authority
  changed.

### Removed

- The unused `RNG_SEED = 42` constant in `scripts/_config.py`, so it cannot be
  mistaken for an H01 execution seed; a dated correction is recorded in
  manifest section 4.

## [0.1.1] - 2026-09-22

### Added

- Added [`docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md`](docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md),
  a documentation-only option set for the open H01 basin/ocean-mask support
  decision: basin boundary authority, geometry conventions, ocean-mask
  semantics, sea-ice and error-field handling, and operator-order confirmation.
  It states alternatives and trade-offs, selects nothing, and changes no terms,
  data, or execution authority. Referenced from the execution manifest, the
  owner review ledger, and the documentation index.
- Added [`docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md`](docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md),
  a documentation-only option set for the open H01 statistical lock: inner
  split, season-year block unit, effective-support rule, resampling and
  interval method, multiplicity family and procedure, climate-regime
  treatment, and stability/result-class criteria. Its season-year counts are
  arithmetic consequences of the frozen calendar; it performs no calculation on
  data, selects nothing, and changes no terms, data, or execution authority.

### Changed

- Released `v0.1.1`, a documentation-only engineering release carrying the two
  H01 owner option sets. No research gate moved, and no terms, data, or
  execution authority changed.

## [0.1.0] - 2026-09-15

### Added

- Recorded owner decisions of 2026-09-15 in the H01 execution manifest and
  owner-review ledger: SHA-256 is confirmed as the checksum algorithm, and the
  disclosed-conflict independent-reviewer arrangement is accepted as sufficient
  independence. The reviewer's own acceptance of the review plan remains
  pending. No data, terms, or execution authority changed.
- Added an "Open owner-only items" list to `AGENTS.md`, `README.md`, and
  `docs/AGENT_HANDOFF.md` enumerating the five actions that remain the
  owner's alone: the next release version decision, the Earthdata
  account/terms review, the OISST/ERA5/MERRA-2 terms rows, basin/ocean-mask
  selection, and the optional GitHub release/branch-protection follow-up.
- Added [`docs/RELEASE_PROCESS.md`](docs/RELEASE_PROCESS.md) defining the branch,
  tag, and release structure, and enforced it in
  `scripts/check_policy_consistency.py`.
- Added a public-domain dedication (The Unlicense) for the repository's original
  code and documentation, an `AUTHORS.md` courtesy-credit record, and explicit
  statements that upstream data licenses and source attribution requirements
  remain in force. No decision gate or data authorization changed.
- Added `docs/MANUSCRIPT_ATTRIBUTION.md` and recorded the composite AI model
  provenance behind the `theonlymuffinbot` identity (Anthropic Claude Opus 5,
  OpenAI GPT-5.6 Terra and Sol, and xAI Grok 4.5) across the README, agent
  entry points, `AUTHORS.md`, and `CITATION.cff`. Scientific direction and
  accountability remain with Christopher Melhauser.
- Added a dated repository documentation/handoff review record, corrected the
  stale CI environment comment, and linked the review through agent entry
  points. No owner decision or H01 execution authority changed.
- Added an immutable, strict-conda-forge macOS ARM64 development environment
  lock (Python 3.12.13 and exact package MD5 artifacts), its integrity/update
  protocol, and cross-client setup guidance. This engineering control does not
  authorize H01 data access or execution.
- Added and passed the standalone [Decision 0006 GF4-A synthetic control
  rehearsal](docs/GF4_A_SYNTHETIC_REHEARSAL.md): fully synthetic in-memory
  declaration, tile-budget, complete-event split, purge, multiplicity, and
  resume checks with 100% test coverage. It creates no data, cache, schema,
  pipeline stage, scientific result, or H01 execution authority.

### Changed

- Released `0.1.0`: moved all five version sources together, plus the
  `gucm_aws` adapter version and current-version references across the docs.
  `main` now carries GitHub branch protection blocking force-pushes and
  deletion, documented in `docs/RELEASE_PROCESS.md`. The owner-only lists in
  `AGENTS.md`, `README.md`, and `docs/AGENT_HANDOFF.md` now show the four
  remaining H01 items. The repository remains private.
- Split CI into a single lint job (policy consistency, Ruff, mypy) and a
  Python 3.10--3.12 test matrix, adopted `uv` installs, and dropped duplicate
  push triggers on topic branches (`5659c8d`, which landed without a changelog
  entry).
- Completed a full 155-file Markdown freshness sweep and recorded it as a new
  dated [documentation review](docs/DOCUMENTATION_REVIEW.md) superseding the
  2026-08-17 record. It corrected a `README.md` rule still requiring CI on the
  retired `v*` **branch** pattern; refreshed every row of the stale
  [H01 owner-review ledger](docs/GF4_DP_01_H01_OWNER_REVIEW.md), which still
  showed the independent reviewer as pending and re-requested the retention
  check and lock/code-revision binding already completed; resolved a
  self-contradiction in [execution manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md)
  section 4; cross-referenced the byte-identical digest reproductions in the
  dated [GF4-A rehearsal record](docs/GF4_A_SYNTHETIC_REHEARSAL.md); and added
  the missing `scripts/gf4a_synthetic_rehearsal.py`,
  `scripts/setup_git_remotes.sh`, and `.pre-commit-config.yaml` entries to the
  `AGENTS.md` layout. No decision gate, H01 authorization, or scientific scope
  changed.
- Rebound the execution manifest's code-revision, rehearsal-digest, and
  environment-lock evidence table (`docs/GF4_DP_01_EXECUTION_MANIFEST.md`
  section 4) to the current repository `HEAD` and the 2026-08-22-refreshed
  lock hash; the previous binding still referenced the 2026-08-11 revision and
  superseded lock hash. Recomputing the rehearsal at the current revision
  reproduced the same control digest byte-identically. No H01 authorization
  changed.
- Replaced the version-named development branch with a version-independent one:
  active development moved from `v0.0.1` to `develop`, leaving `main` as the
  stable trunk and default branch. A branch named `v0.0.1` collides with the
  release tag `v0.0.1` — with both refs present, `git rev-parse` resolves to the
  tag while `git checkout` selects the branch, and Git only warns that the
  refname is ambiguous. The repository consequently had zero tags and zero
  releases. Branch names no longer encode a version; versions exist only as
  annotated `vMAJOR.MINOR.PATCH` tags cut from `main`. CI now also runs on
  `develop`, topic branches, and `v*` tags, and the `pyproject.toml`
  documentation/changelog URLs point at `main` instead of a version-named branch.
- Refreshed the macOS ARM64 development environment lock under the manifest
  environment policy: Python `3.12.13` to `3.12.14`, Ruff `0.16.2` to `0.16.4`,
  mypy `2.3.0` to `2.3.1`, boto3 `1.43.68` to `1.43.78`; 89 packages re-pinned
  with MD5 artifact fragments; new lock SHA-256
  `bb115841a9b867f6c0ddd28ddfaf8ffe427666b2a8cb38ab7ab28a14e0e08c74`. The
  `pyproject.toml` and pre-commit tool pins were moved with it so the lock, the
  local gate, and CI stay on identical tool versions. The GF4-A synthetic
  rehearsal reproduced its control digest byte-identically across the change.
- Drafted the documentation-only fields of the
  [H01 execution manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md): the
  instantiated lineage DAG with a per-arrow evidence register, the basin
  x ocean-mask/crosswalk ledger scaffold, the request-payload and checksum
  recording format, and the rehearsal code-revision/seed-scope binding. Basin
  names, geometry, CRS, ocean mask, provider terms, and asset checksums remain
  deliberately unresolved; no data, terms, provider, or execution authority
  changed.
- Strengthened the coverage gate from statement-only to statement *and* branch
  coverage on both suites, and added the test for the one conditional path this
  exposed (release-metadata checks were skipped without failing when the
  packaged version was unparseable). Both suites remain at 100%.
- Restricted the CI workflow's `GITHUB_TOKEN` to `contents: read`; the workflow
  only reads the checkout and publishes nothing.
- Enforced the previously declared but unexecuted static type check: fixed a
  latent `mypy` error in `scripts/gf4a_synthetic_rehearsal.py`, added `mypy` to
  `./scripts/quality_gate.sh` and CI, and pinned `mypy==2.3.0` to the version
  recorded in the macOS ARM64 development lock. No runtime behavior changed.
- Extended `scripts/check_policy_consistency.py` to guard the licensing,
  attribution, and AI model-provenance files, and to fail when `CITATION.cff`
  or `.zenodo.json` versions drift from `pyproject.toml`. Added the matching
  archive metadata (description and provenance note) to `.zenodo.json`.
- Recorded the owner-approved H01 terms intent, retention, regionalization,
  statistical, resource, and environment choices in the execution-manifest
  evidence. Decision 0011 accepts a narrow Earthdata account/terms review
  only; it cannot authorize a data action.
- Prepared an H01 owner pre-execution review package that consolidates the
  evidence-backed manifest state, refreshed official-source references, and
  the explicit owner choices still needed before an execution decision can be
  requested. It records scoped owner choices but does not authorize a data
  action or H01 execution.
- Locked agent-context docs to the live Decision 0001--0011 / H01 state:
  expanded `AGENTS.md` layout for H01 artifacts and tightened
  `scripts/check_policy_consistency.py` so CI fails if those decision records
  or agent-facing Decision 0010 / execution-manifest phrases drift.
- Prepared documentation-only H01 execution-manifest evidence: official
  candidate-source access/terms findings, category-level lineage restrictions,
  and a proposed support/split/UQ/reproducibility design lock. The canonical
  manifest is now evidence-backed but incomplete. Before subsequent owner
  terms records, no provider terms, credentials, data access, cache, analysis,
  scientific result, GF5, or peril-local authorization changed.
- Accepted GF1 physical-variable/leakage governance (Decision 0007) and GF2
  source-role, terms, vintage, and lineage governance (Decision 0008) only.
  Decision 0009 authorized H01 review-package preparation, and Decision 0010
  accepts the GF4-DP-01-H01 research design with a hard pre-execution hold.
  Candidate sources have proposed roles within H01 only; no source or product
  is globally accepted. The later owner H01-only terms records and Decision
  0011's narrow Earthdata account/terms exception do not authorize data
  retrieval, cache, analysis, scientific result, GF5 handoff, or peril-local
  D2--D7 work. The next task is to complete and obtain owner approval for the
  execution manifest, then stop.
- Completed a final repository-readiness audit: reconciled GF4-A versus
  data-bearing GF4-DP wording, indexed current OISST/ESA CCI/SMAP GF2 research
  leads with official-source/terms caveats, and refreshed the pre-commit hook
  configuration. No decision gate, data authorization, source selection, or
  implementation authority changed.
- Completed the research-only GF1--GF3 owner-review package: an all-peril
  physical-hypothesis/leakage matrix, source-vintage/lineage and
  pairwise-independence controls, descriptive dependence/regionalization
  safeguards, and six newly indexed evidence cards. No source, method, grid,
  cache, or numerical study was accepted.
- Added the requested GF4 controlled-study package, separating a synthetic
  no-primary-data rehearsal from a future data-bearing descriptive study whose
  terms, source, lineage, estimand, and reproducibility gates remain open.
- Accepted GF3 descriptive dependence/regionalization governance (Decision
  0005) and the strictly synthetic, no-primary-data GF4-A protocol rehearsal
  (Decision 0006). GF1, GF2, data-bearing GF4-DP-01, GF5, and all peril-local
  packages remain unresolved; no source, data, numerical result, grid, cache,
  schema, or peril method was authorized.
- Accepted GF0 as an all-peril Global Foundation charter, clarified that the
  retained TC intent is one peril-local branch rather than a global gate, and
  added the research-only all-peril dependency map. GF3 is non-authorizing
  governance; GF4-A is a synthetic-only exception; data-bearing GF4-DP and
  GF5 still gate later peril-local D2--D7 implementation packages.
- Simplified GitHub Actions to a single CI job aligned with
  `./scripts/quality_gate.sh` (policy, lint/format, 100% coverage, dry-runs);
  removed the separate AWS-only workflow job and pinned `ruff==0.16.2`.
- Added a contract-oriented target architecture, decision-record directory,
  organized research-corpus lanes, versioned schema location, and project-wide
  research-first delivery plan.
- Added the parallel-agent operating model with single-writer integration rules.
- Added a tool-neutral cross-agent handoff guide for ChatGPT, Cursor, Claude,
  and human collaborators.
- Made pipeline stage selection reject unregistered requests instead of silently
  accepting them; expanded policy consistency coverage for planning artifacts.
- Completed the initial and recency research evidence passes across all
  in-scope perils, updated the public-data lead audits, and added the ordered
  owner decision register. No peril method or data product was selected.
- Tightened the pre-decision path: data-admission states, decision lifecycle,
  pilot package templates, evidence-pass provenance, static Markdown-link
  checks, non-mutating pipeline/AWS dry runs, and recursive format/syntax gates.
- Removed unused placeholder directories, an unexercised Docker delivery
  surface, a redundant dependency pointer, and a stale duplicate handoff;
  made project descriptions self-contained.

## [0.0.1] - 2026-08-09

### Added

- Greenfield reset: removed prior GUCM scaffold.
- Research-first engineering substrate (scripts helpers, quality gate, CI,
  origin-only remotes, AWS adapter skeleton, agent docs).
- Master plan (`docs/PLAN.md`) for research-corpus-first, AI-first global
  multi-peril hazard development with **theonlymuffinbot**.

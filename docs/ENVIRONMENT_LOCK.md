# Development environment lock

Status: current immutable development reference for macOS ARM64; not an H01
execution acceptance

Date: 2026-10-04 (supersedes the 2026-08-22 lock, which superseded 2026-08-11)
Last updated: 2026-10-18 (the Pylint row and the 2026-10-05 gate note)
AI contributor: theonlymuffinbot

## Scope and boundary

[`../environment/osx-arm64-explicit.lock`](../environment/osx-arm64-explicit.lock)
is the reproducible development environment for this repository on macOS ARM64.
It is an exact Conda artifact lock, not a general solver specification and not
a substitute for a future H01 manifest's code revision, request digests, seed
scope, or independent review. It creates no data access, cache, scientific
result, GF5 evidence, or peril implementation authority.

The portable project specification remains [`../environment.yml`](../environment.yml).
Use that file only to propose a future resolution; use the explicit lock to
reproduce this dated macOS ARM64 environment.

## Locked resolution

| Control | Recorded value |
|---|---|
| Resolver | Micromamba `2.9.0` |
| Channels | `conda-forge` only, strict channel priority |
| Platform at lock | `osx-arm64` — Darwin `27.0.0`, `arm64` |
| Python | `3.12.14` |
| Core scientific stack | NumPy `2.5.3`, pandas `3.0.6`, SciPy `1.18.1`, PyYAML `6.0.3` |
| H01 readers and geometry (added 2026-10-04 for H01 Stage A) | netCDF4 `1.7.4`, ecCodes library and `python-eccodes` `2.49.0` (with GRIB samples and definitions), shapely `2.1.2` |
| Runtime/support stack | requests `2.34.2`, tenacity `9.1.4`, tqdm `4.70.1`, boto3 `1.43.107` |
| Development stack | pytest `9.1.1`, pytest-cov `7.1.0`, pytest-timeout `2.4.0`, Ruff `0.16.4`, mypy `2.3.1`, pre-commit `4.6.2` |
| Artifact integrity | Every package URL in the lock carries its resolved MD5 artifact fragment. |
| Lock-file SHA-256 | `65d50807839b707b34f1de9019c5b08ec284b2673f68b6c093a6f30780cd1d05` |
| Packages locked | 128, every URL carrying its resolved MD5 fragment |
| Tool-pin alignment | `pyproject.toml` pins Ruff `0.16.4` / mypy `2.3.1` and `.pre-commit-config.yaml` pins `v0.16.4` to match this lock |
| Pylint | `pyproject.toml` pins Pylint `4.1.3` in the `dev` extra. It is deliberately not in this lock, which the H01 Stage D run binds; `scripts/quality_gate.sh` runs it from a helper environment under `.git/pylint-venv` that reuses the locked packages and adds nothing to them. CI installs it from the `dev` extra |

All external Python dependencies are installed from the exact Conda artifacts
in the lock. The local GUCM-H project is then installed editable without
resolving or downloading dependencies.

## Setup and verification

Install a current Micromamba compatible with macOS ARM64, then run from the
repository root:

```bash
micromamba create --name gucm --file environment/osx-arm64-explicit.lock
micromamba activate gucm
python -m pip install --no-build-isolation --no-deps -e ".[aws,dev]"
shasum -a 256 environment/osx-arm64-explicit.lock
./scripts/quality_gate.sh
```

The `shasum` result must equal the SHA-256 above before the environment is
treated as this lock. The editable installation intentionally requires the
checked-out repository; it does not change the pinned third-party packages.

The lock is platform-specific. Do not attempt to use it on Intel macOS, Linux,
or Windows. Resolve, test, and commit a separately named lock for each platform.

## Validation record

The lock content was generated with:

```bash
micromamba list --explicit --md5
```

against a clean strict-channel resolve of `environment.yml`, and its package
URLs were compared byte-for-byte with that resolver output. The project was
then installed using the no-build-isolation/no-dependencies command above and
the environment successfully imported `numpy`, `pandas`, `scipy`, `yaml`,
`pytest`, and `boto3`. The repository quality gate is rerun for the commit
which changes this document or the lock.

### 2026-08-22 refresh verification

Performed under the manifest environment policy, which requires resolving the
then-current compatible stack, verifying the synthetic rehearsal, and re-pinning
immutably at each manifest revision. In the refreshed `gucm` environment:

- Ruff `0.16.4` reported no lint findings and 32 files already formatted.
- mypy `2.3.1` reported no issues in 10 source files.
- Both suites held 100% statement and branch coverage (277/86 substrate, 36/6
  AWS adapter), and both dry-runs succeeded.
- The [GF4-A synthetic rehearsal](GF4_A_SYNTHETIC_REHEARSAL.md) reproduced
  control digest `c67c2b8a506fb19f35a82225ca4d54d43073e782ac8705e68eb97c624aaa3c2c`
  **byte-identically** to the value recorded on 2026-08-11, across the Python
  `3.12.13` to `3.12.14` change and the refreshed scientific stack. The
  rehearsal has no stochastic component, so this is an exact-match check rather
  than a tolerance comparison.
- Recreating the environment from the new lock resolves all 89 packages with no
  additional download.

### 2026-10-04 refresh verification (H01 Stage A)

Performed under the owner's 2026-10-04 acceptance of the H01 execution manifest,
which authorizes a new lock with NetCDF and GRIB readers in Stage A:

- `environment.yml` added `netcdf4`, `eccodes`, `python-eccodes`, and
  `shapely`. Ruff and mypy are pinned to `0.16.4` and `2.3.1` so that the
  `pyproject.toml` and pre-commit pins stay aligned.
- The environment was resolved fresh with Micromamba `2.9.0` against strict
  `conda-forge`. Everything else moved to its latest compatible version; Python
  stayed at `3.12.14`.
- Recreating an environment from the new lock reproduced its 128 package URLs
  and MD5 fragments **identically**.
- **Correction, same day:** the first quality-gate run reported for this
  refresh did not use the new environment. `scripts/quality_gate.sh`
  preferred a git-ignored repository `.venv`, created 2026-08-09 on Homebrew
  Python, over the active environment. The gate now uses an active
  conda/micromamba environment first (`CONDA_PREFIX`), and prints the
  interpreter it uses. Rerun in `gucm` rebuilt from this lock, the full gate
  passed with 100% statement and branch coverage on both suites. The direct
  checks below always ran in the locked environment. Earlier records of gate
  runs "in `gucm`" could not have run there whenever that `.venv` existed;
  their direct environment checks are unaffected.
- The GF4-A rehearsal reproduced control digest
  `c67c2b8a506fb19f35a82225ca4d54d43073e782ac8705e68eb97c624aaa3c2c`
  byte-identically.
- Both H01 seed test vectors (bootstrap and permutation, `NA`/`DJF`/`T1`)
  reproduce under NumPy `2.5.3`.
- The H01 manifest's section 4 binding still names the 2026-08-22 lock. The
  new hash was bound in the Stage A gate record (bound in the Stage A gate,
  2026-10-05) when Stage A completed.

CI installs from PyPI, not this lock. The pip `eccodeslib` binary wheels cover
only Python 3.11 and later, so CI installs the system ecCodes library with
`apt` for every Python version it tests.

The superseded 2026-08-22 lock hashed to
`bb115841a9b867f6c0ddd28ddfaf8ffe427666b2a8cb38ab7ab28a14e0e08c74` (89
packages). The superseded 2026-08-11 lock hashed to
`0832f55e17a6922947dde46c28be5573c5c0f84a26a9ac6fbaa417cc42e272b0`. Recording it
here keeps the prior reproducibility event auditable; it is not a fallback
environment.

## Update protocol

The owner-approved policy is **latest compatible at lock, then immutable**.
Any update is a new reproducibility event, not an in-place refresh:

1. Review and update `environment.yml` deliberately.
2. Resolve with the current Micromamba against strict `conda-forge` only.
3. Generate a new platform-specific explicit lock including artifact MD5
   fragments; never hand-edit a version or checksum.
4. Install the local project with `--no-build-isolation --no-deps`, run the
   full quality gate, and record platform, resolver, date, direct versions,
   and lock SHA-256 here.
5. Commit the new lock and its documentation together. A future H01 manifest
   must reference the accepted file hash and its exact project revision; it
   may not silently substitute a newer lock.

This development control did not itself settle H01 provider terms, Earthdata
account evidence, the basin/ocean-mask ledger, the lineage-arrow resolutions,
the execution per-stratum seeds, the configuration digest, the complete H01
manifest, or the independent reviewer's acceptance of the review plan. Those
were settled separately in the execution manifest, which the owner accepted on
2026-10-04 (section 5).

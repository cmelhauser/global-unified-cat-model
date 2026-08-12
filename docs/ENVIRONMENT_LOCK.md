# Development environment lock

Status: current immutable development reference for macOS ARM64; not an H01
execution acceptance

Date: 2026-08-11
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
| Platform at lock | `osx-arm64` — Darwin `25.6.0`, `arm64` |
| Python | `3.12.13` |
| Core scientific stack | NumPy `2.5.2`, pandas `3.0.5`, SciPy `1.18.0`, PyYAML `6.0.3` |
| Runtime/support stack | requests `2.34.2`, tenacity `9.1.4`, tqdm `4.70.0`, boto3 `1.43.68` |
| Development stack | pytest `9.1.1`, pytest-cov `7.1.0`, pytest-timeout `2.4.0`, Ruff `0.16.2`, mypy `2.3.0`, pre-commit `4.6.2` |
| Artifact integrity | Every package URL in the lock carries its resolved MD5 artifact fragment. |
| Lock-file SHA-256 | `0832f55e17a6922947dde46c28be5573c5c0f84a26a9ac6fbaa417cc42e272b0` |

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

This development control does not settle H01 provider terms, Earthdata account
evidence, the basin/ocean-mask ledger, the complete H01 manifest, or reviewer
identity. Those remain independently gated.

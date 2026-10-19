# Reproducible environments

This directory contains immutable, platform-specific environment resolutions.
It contains no credentials, source data, caches, results, or H01 assets.

| File | Scope |
|---|---|
| [`osx-arm64-explicit.lock`](osx-arm64-explicit.lock) | Exact conda-forge package artifacts, builds, and MD5 fragments resolved for macOS ARM64 on 2026-10-04, including the H01 NetCDF, GRIB, and geometry readers (supersedes the 2026-08-22 lock). |

Use [`../docs/ENVIRONMENT_LOCK.md`](../docs/ENVIRONMENT_LOCK.md) for setup,
integrity verification, validation scope, and the procedure for creating a new
lock. Do not silently update this file with a live solve.

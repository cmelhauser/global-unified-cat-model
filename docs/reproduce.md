# Reproducibility

```bash
micromamba create --name gucm --file environment/osx-arm64-explicit.lock
micromamba activate gucm
python -m pip install --no-build-isolation --no-deps -e ".[aws,dev]"
./scripts/quality_gate.sh
python3 run_pipeline.py --dry-run
```

The checked-in macOS ARM64 lock, its exact package artifacts, and integrity
check are documented in [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md). On another
platform, do not reuse that lock: prepare and validate a separate explicit
platform lock under the documented update protocol.

Secrets (when data download stages exist): use environment variables only
(e.g., CDS API credentials). Never commit keys.

The v0.0.1 substrate supports Python 3.10+; the supplied immutable macOS ARM64
Micromamba lock targets Python 3.12.13. An accepted data-bearing GF4-DP
package must state
the reproducibility environment and immutable code/configuration inputs for its
exact controlled global research study before any resulting analysis is
retained or reported. For a peril result, the compatible accepted D6 package
must choose a reproducible environment-lock format and record its immutable
hash in every science manifest before the first data or model result is
released. The required all-peril path is GF5, then a peril-local intent and
D2--D7 package, as shown in the
[peril dependency map](PERIL_DEPENDENCY_MAP.md); neither reproducibility route
selects a reanalysis product or hazard method.

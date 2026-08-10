# Reproducibility

```bash
micromamba create -f environment.yml
micromamba activate gucm
pip install -e ".[aws,dev]"
./scripts/quality_gate.sh
python3 run_pipeline.py --dry-run
```

Secrets (when data download stages exist): use environment variables only
(e.g., CDS API credentials). Never commit keys.

The v0.0.1 substrate is continuously tested on Python 3.10--3.12; the supplied
Micromamba environment targets Python 3.11. An accepted data-bearing GF4-DP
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

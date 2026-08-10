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
Micromamba environment targets Python 3.11. D6 must choose a reproducible
environment-lock format and record its immutable hash in every science manifest
before the first data or model result is released.

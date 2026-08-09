# Reproducibility

```bash
micromamba create -f environment.yml
micromamba activate gucm
pip install -e ".[dev]"
./scripts/quality_gate.sh
python run_pipeline.py --dry-run
```

Secrets (when data download stages exist): use environment variables only
(e.g., CDS API credentials). Never commit keys.

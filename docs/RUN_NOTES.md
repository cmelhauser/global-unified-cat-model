# Run notes

No science pipeline run exists yet (v0.1.0 substrate only).

Canonical bootstrap:

```bash
python3 run_pipeline.py --dry-run
```

This command prints a non-mutating bootstrap status record. It does not create
a provenance manifest, data cache, log, or science artifact.

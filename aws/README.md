# Optional AWS / Fargate adapter (skeleton)

This package mirrors the engineering home for cloud execution from
`us-hail-cat-model/aws`, adapted as `gucm_aws`.

**Status (v0.0.1):** configuration + CLI dry-run stub only. Full ECS/CDK
orchestration is deferred until shared ERA5 backbone and peril stages exist.

```bash
PYTHONPATH=aws python3 aws/run_pipeline_aws.py --dry-run
```

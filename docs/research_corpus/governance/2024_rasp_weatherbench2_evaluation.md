# Rasp et al. (2024) — contemporary benchmark evaluation design

## Citation and access

Rasp, S., Hoyer, S., Merose, A., et al. (2024). *WeatherBench 2: A benchmark
for the next generation of data-driven global weather models*. Journal of
Advances in Modeling Earth Systems, 16, e2023MS004019.
https://doi.org/10.1029/2023MS004019. An open preprint is available at
https://arxiv.org/abs/2308.15560.

## What is new relative to the first governance pass

WeatherBench 2 updates the benchmark framing with an open evaluation framework,
publicly available baseline/ground-truth data, headline scores, and stated
caveats. It is current evidence that reproducible evaluation requires fixed
data, baselines, metric definitions, and acknowledgement of benchmark limits.

## GUCM-H relevance and limits

The source supports versioned evaluation configuration, declared baselines, and
reproducible score calculation for any later ML comparison. It is a weather
forecast benchmark, not a hazard-model validation protocol: its variables,
lead times, data, and scores cannot be adopted as universal hazard targets or
metrics.

## Method and validation implications

Any candidate ML component must register its data/feature versions, train/tune/
final-evaluation split, deterministic baseline, metric/tolerance, calibration
diagnostic where relevant, OOD rule, and fallback before the final evaluation is
opened. The split must additionally follow GUCM-H peril-event lineage controls.

## GUCM-H decision supported

Supports the ML-governance and evaluation-manifest decision template. It does
not approve ML, training data, a weather foundation model, or a peril metric.

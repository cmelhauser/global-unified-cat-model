# Rasp et al. (2020) — benchmarked data-driven evaluation

## Citation and access

Rasp, S., Dueben, P. D., Scher, S., Weyn, J. A., Mouatadid, S., & Thuerey, N.
(2020). *WeatherBench: a benchmark data set for data-driven weather forecasting*.
Journal of Advances in Modeling Earth Systems, 12, e2020MS002203.
https://doi.org/10.1029/2020MS002203. An open preprint is available at
https://arxiv.org/abs/2002.00469. Access status: open preprint; verify data and
code licences independently.

## Relevance and proposed role

The paper motivates fixed evaluation data, transparent baselines, and common
metrics for comparing data-driven approaches. It supports GUCM-H's governance
rule that ML is optional and cannot replace a declared physics/statistics
baseline without out-of-sample comparison.

## Method and validation implications

Every proposed ML component needs a pre-specified split that prevents temporal
and event leakage, baseline metric/tolerance, calibration and uncertainty
diagnostics where relevant, OOD detection, and a deterministic fallback.
Benchmark datasets derived from a model's input data cannot automatically serve
as independent hazard validation.

## Limitations and uncertainty

WeatherBench is a weather-forecasting benchmark, not a catastrophe-hazard
model-validation protocol. Peril-specific validation endpoints and event
definitions still require their own cited evidence.

## GUCM-H decision supported

Supports the ML-governance decision template only; it does **not** approve an
ML approach or a common metric for all perils.

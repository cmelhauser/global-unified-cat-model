# TC-GEN: ML-weather-model tropical-cyclone downscaling evidence

**Record type:** state-of-the-art ML evidence; not a method adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` ML eligibility gate, baseline comparison, and reproducibility requirements.

## Citation and access

Jing, R., J. Gao, Y. Cai, D. Xi, Y. Zhang, Y. Fu, K. Emanuel, N. S.
Diffenbaugh, and E. Bendavid (2024), *TC-GEN: Data-Driven Tropical Cyclone
Downscaling Using Machine Learning-Based High-Resolution Weather Model*,
**Journal of Advances in Modeling Earth Systems**, 16, e2023MS004203,
doi:[10.1029/2023MS004203](https://doi.org/10.1029/2023MS004203). The article
is published open access. Figure/result data are deposited at
[Dryad](https://doi.org/10.5061/dryad.t1g1jwtbg); that deposit is evidence for
reproducibility, not an authorization to use all underlying inputs.

The method uses a pre-trained ML global weather model, historical reanalysis,
and historical TC information. Check the model weights, upstream reanalysis,
best-track release, Dryad deposit, and all software licences separately before
any use. Public availability of an article or result archive is not a blanket
licence for model weights or derived primary inputs.

## Scope, data, and method relevance

- **Method:** TC-GEN creates synthetic storm seeds, blends them into an
  environmental state, evolves the storm/environment with an ML global weather
  model, then uses a learned correction for intensity/pressure and extracts
  outer size from simulated wind fields. Its stated distinction is asymmetric
  surface-wind representation with storm--environment interaction.
- **Reported comparisons:** the study compares track density, landfall
  frequency and intensity, and outer-size metrics with historical observations
  and two downscaling approaches. Those comparisons are relevant evaluation
  dimensions, not a validated GUCM-H result.
- **Candidate role:** a future ML benchmark only, after a physics/statistics
  baseline has passed predeclared out-of-sample checks. It does not authorize a
  direct ML-to-hazard pipeline or remove the need for a separately selected
  sparse wind-footprint calculation.

## What is new relative to the existing TC cards

The existing TC synthesis correctly excludes ML from first selection. This card
adds a concrete 2024 frontier architecture and exposes the extra components
that must be governed—synthetic-seed generation, state blending, pretrained
weather-model provenance, learned bias correction, and size extraction. It
therefore strengthens the project rule that an ML method needs an explicit
baseline, OOS tolerance, OOD detector, and fallback; it does not relax it.

## Validation, uncertainty, and limits

- Reproduce only with complete-storm and complete-season/basin temporal
  holdouts. Reanalysis frames, seed prototypes, bias-correction training, and
  hyperparameter selection must be isolated from the final test storms and
  periods to prevent temporal/storm leakage.
- Require output-specific metrics: occurrence/genesis, track and landfall,
  maximum intensity, wind-radius/outer-size, and sparse-footprint spatial
  exceedance each need separate tolerances. Historical best tracks are not
  independent validation if they influence model construction or correction.
- The reported 0.25-degree ML-weather-model scale and its reanalysis training
  distribution do not resolve TC inner-core structure. Learned intensity
  correction can conceal distribution shift rather than remove it; it must be
  assessed by basin, era, intensity tail, and climate/environment regime.
- An eventual candidate requires OOD monitoring over input environmental state,
  genesis/track/size regimes, and model/version changes, with a deterministic
  action: abstain or fall back to the accepted non-ML baseline. Retain model
  weights, inference configuration, seed state, input hashes, and output
  provenance.

## Non-adoption gate

No ML selection is made. `TC-01` must first approve a non-ML baseline and its
holdouts/tolerances; a later decision must then approve weights and licence,
input/feature contract, OOD boundary, fallback, compute/reproducibility plan,
and independent footprint validation. TC-GEN remains **UNSELECTED**.

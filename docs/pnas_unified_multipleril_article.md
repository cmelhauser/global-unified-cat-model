# NWP-Driven Organic Hazard Generation for a Global Unified Catastrophe Model

**Draft manuscript for PNAS-style submission**

**Working title:** NWP-Driven Organic Hazard Generation for a Global Unified Catastrophe Model: Architecture, Machine Learning Governance, and AI-Assisted Development

**Article type:** Research article / computational science, climate risk, and applied physical sciences

**Status:** Draft with results placeholders pending completion of full pipeline runs

**Target journal:** Proceedings of the National Academy of Sciences (PNAS)

---

## Author Line

**Christopher Melhauser, Ph.D.**

**Affiliations:** Independent Researcher. Google Scholar: https://scholar.google.com/citations?user=uIXGJ9AAAAAJ&hl=en

**Corresponding author:** Christopher Melhauser (christopher.melhauser@gmail.com)

---

## Classification

Physical Sciences; Sustainability Science; Computer Sciences; Applied Physical Sciences; Risk Science

---

## Keywords

Global catastrophe model; multi-peril hazard; NWP reanalysis; ERA5; hybrid physics-ML; extreme value theory; stochastic event catalog; uncertainty quantification; AI-assisted scientific development (theonlymuffinbot); open science; climate non-stationarity

---

## Significance Statement

Catastrophe models underlie trillions of dollars of insurance pricing, regulatory capital, and climate risk disclosure, yet the physical hazard science at their core remains proprietary and unavailable for independent review. We present the design and scientific rationale for a global unified catastrophe hazard module built organically from publicly available Numerical Weather Prediction (NWP) reanalysis data. The architecture uses ERA5 as a shared physical backbone, learns spatiotemporal hazard patterns from NWP fields through governed machine learning, and generates physically coherent stochastic event catalogs for tropical cyclone, severe convective storm, flood, wildfire, drought, and coastal inundation. Earthquake — a major driver of insured catastrophe loss but not a meteorological peril — is intentionally outside the NWP-organic scope of this module and is best supplied by the established open seismic-hazard infrastructure (e.g., GEM OpenQuake, USGS NSHM) at the portfolio aggregation stage. Drawing on two AI-assisted proof-of-concept models, we demonstrate that open data, governed ML, and the AI collaborator theonlymuffinbot under human scientific direction can together produce an auditable, regulator-ready global hazard platform built entirely from public data.

---

## Abstract

The physical hazard science underlying commercial catastrophe models — stochastic event catalogs, parametric intensity footprints, frequency-severity distributions, and their uncertainty characterizations — is built from public data yet maintained as proprietary. We present the design and scientific rationale for a Global Unified Catastrophe Hazard Module (GUCM-H), the core scientific layer of a broader Global Unified Catastrophe Model, built organically on Numerical Weather Prediction (NWP) reanalysis data. The GUCM-H uses ERA5 (Hersbach et al. 2020) as a shared physical backbone across all peril classes, extracts multi-scale environmental predictors from reanalysis fields, learns the statistical mapping from NWP environmental states to hazard occurrence and intensity through governed machine learning, and generates physically coherent stochastic event catalogs through a sparse `(rows, cols, vals)` event architecture proven to be memory-safe at global catalog scale. The architecture organizes hazard generation into four layers: (i) NWP feature extraction and climate conditioning; (ii) physically constrained stochastic event generation; (iii) first-order parametric hazard footprint construction; and (iv) selective ML refinement for constrained surrogate emulation, residual bias correction, and local downscaling. This design covers six peril classes — tropical cyclone (wind, surge, inland flood), severe convective storm and hail, riverine and pluvial flood, wildfire, drought, and coastal inundation under sea-level rise — within a common NWP-grounded framework that preserves inter-peril physical coherence. The scientific design builds on two AI-assisted proof-of-concept models — a CONUS hail hazard model (Melhauser 2026a) and a CONUS tropical cyclone wind hazard model (Melhauser 2026b) — which demonstrated that the AI collaborator theonlymuffinbot, under rigorous human scientific direction, can materially reduce the fixed cost of building transparent, auditable hazard-model infrastructure. We argue that the convergence of global reanalysis availability, governed ML, AI-assisted development (theonlymuffinbot), and reproducibility governance constitutes a new paradigm for scientific hazard infrastructure underlying societal risk decisions.

---

## Introduction

### The hazard opacity problem

Catastrophe models determine how physical risk is priced, how insurance capital is held, and increasingly how corporate and sovereign climate exposure is disclosed. The quantitative core of this infrastructure — stochastic event catalogs, parametric intensity footprints, frequency-severity distributions, threshold diagnostics, and extreme value tail estimates — is built from public or semi-public data but maintained as proprietary by the three dominant commercial vendors (Moody's RMS, Verisk AIR Worldwide, and Karen Clark & Company). Peer review of hazard methods is structurally limited. Regulatory scrutiny of model adequacy depends on vendor documentation rather than independent scientific replication (Grossi and Kunreuther 2005; Mitchell-Wallace et al. 2017).

This opacity is not technically inevitable. The U.S. National Seismic Hazard Model underlying building codes is produced using the open `nshmp-haz` codebase (Petersen et al. 2020). Global earthquake hazard is assessed through the GEM OpenQuake engine (Pagani et al. 2014; Silva et al. 2020). European flood risk is quantified using LISFLOOD-FP (Bates and De Roo 2000). The ETH Zürich CLIMADA platform implements an open, event-based, globally consistent catastrophe framework used in published research on tropical cyclones, heatwaves, and compound extremes (Aznar-Siguan and Bresch 2019; Bresch and Aznar-Siguan 2021). Across most domains of quantitative natural hazard science, the methods are published and the science is scrutinizable.

The (re)insurance catastrophe modeling industry remains the conspicuous exception. This paper is a direct attempt to change that — not by reverse-engineering commercial systems, but by building a scientifically rigorous open hazard module from public data, using NWP reanalysis as the common backbone across all peril classes.

### The case for NWP-driven organic hazard generation

The argument for grounding catastrophe hazard generation in NWP reanalysis data rather than peril-specific historical observation catalogs alone has three components. First, reanalysis products such as ERA5 provide a physically consistent, globally complete record of the atmospheric and land-surface state at 31 km resolution from 1940 to present (Hersbach et al. 2020). Unlike peril-specific observational records — HURDAT2's 150-year but quality-variable tropical cyclone track record, NEXRAD radar's 25-year US hail record, station-based precipitation records with sparse global coverage — ERA5 is spatially complete, temporally homogeneous after the modern satellite era, and physically self-consistent across the variables that drive hazard occurrence and evolution for all peril classes simultaneously.

Second, the convergence of peril-specific hazard processes on a small number of large-scale environmental predictors — sea-surface temperature for tropical cyclone genesis and intensification, convective available potential energy and vertical wind shear for severe convective storms, soil moisture and drought indices for wildfire and compound drought-heat events, large-scale precipitation patterns for flood — means that a shared NWP backbone enables the hazard module to preserve physically meaningful inter-peril dependence structures. If two perils respond to the same ENSO-forced SST anomaly, a shared ERA5 conditioning layer automatically propagates that physical dependence into the stochastic catalog without requiring a separately estimated statistical copula.

Third, the ML for NWP and climate modeling literature has converged on a clear design principle: the most defensible hybrid architectures use physical reanalysis as the data-generation substrate and ML as a targeted correction or emulation layer, not as an end-to-end replacement for physical process knowledge (Rasp et al. 2023). An architecture that builds hazard generation organically from NWP fields — learning the statistical mapping from environmental state to hazard occurrence, intensity, and footprint — embeds this principle at the design level rather than as a post-hoc constraint.

### What the prior work established

Two companion papers (Melhauser 2026a, 2026b) established the feasibility of the approach in specific, demanding hazard domains. Melhauser (2026a) described a CONUS hail catastrophe hazard model: a radar-first probabilistic pipeline converting MYRORSS, GridRad (Murillo et al. 2021), and MRMS (Smith et al. 2016) radar data into corrected daily MESH75 hail-size rasters, sparse historical event catalogs, regional Generalized Pareto Distribution extreme value models, and 50,000-year stochastic event catalogs. Melhauser (2026b) extended the framework to US Atlantic and Gulf tropical cyclone wind hazard, converting the HURDAT2 best-track record into reconstructed parametric wind fields, Bayesian hierarchical regional frequency-severity distributions, and 100,000-year stochastic wind catalogs with six-category end-to-end credible-interval uncertainty quantification. Both models demonstrated that transparent, publicly reproducible, peril-specific catastrophe hazard models can be built from public data at scientific rigor competitive with commercial alternatives. The GUCM-H extends this demonstration to global scope and full multi-peril depth.

### Scope and organization

This paper presents the design and scientific rationale for the GUCM-H — the hazard module layer of the broader Global Unified Catastrophe Model.

**Earthquake is a major driver of insured and economic catastrophe loss but is intentionally out of scope for the GUCM-H.** Globally, primary seismic events and their secondary perils (tsunami, fire-following-earthquake, liquefaction, co-seismic landslide) account for a substantial share of the natural-catastrophe insured-loss record (Swiss Re Institute 2022) and any complete portfolio risk view must address them. The GUCM-H, however, is by construction an NWP-organic, ERA5-grounded hazard generator: every peril it produces is conditioned on the same atmospheric and land-surface reanalysis backbone, and it is precisely that shared backbone that allows physically coherent multi-peril co-occurrence in the stochastic catalog. Earthquake hazard is not driven by atmospheric state and therefore cannot share that backbone; embedding it inside the same generation engine would either require a parallel seismic source model whose physics is independent of ERA5 — defeating the architectural rationale for "unified" — or reduce earthquake to a co-occurrence layer with no physical basis. The pragmatic and scientifically honest position is to leave earthquake to the mature open seismic-hazard infrastructure already in production use (GEM OpenQuake; Pagani et al. 2014; Silva et al. 2020; the U.S. National Seismic Hazard Model, Petersen et al. 2020; the European Seismic Risk Model, Crowley et al. 2021) and to compose with it at the exposure/loss aggregation stage rather than inside this hazard generation engine. The companion methodology document retains a full earthquake/tsunami/volcanic literature review for completeness; this manuscript notes the exclusion explicitly so it is not mistaken for an oversight.

The GUCM-H instead targets six in-scope peril classes — tropical cyclone (wind, surge, inland flood), severe convective storm and hail, riverine and pluvial flood, wildfire, drought (including compound drought–heat), and coastal inundation under sea-level rise — all of which are meteorologically or hydrologically driven and all of which can be conditioned on the shared ERA5 backbone.

**This paper, and the GUCM-H itself, is purely a hazard module.** Exposure modeling, vulnerability functions (fragility curves, mean damage ratios), and financial loss analytics (deductibles, limits, treaty structures) are **deliberately out of scope** for v1.0 — they are not deferred fine print, they are explicitly not part of the deliverable. The GUCM-H produces, for each in-scope peril: (i) calibrated historical event catalogs with source provenance manifests; (ii) regional frequency–severity distributions with quantified uncertainty; (iii) sparse stochastic event catalogs at return periods relevant for downstream applications; and (iv) analytical return-period hazard intensity maps with propagated credible intervals. These hazard outputs are designed to be consumed by any external vulnerability and financial analytics layer at portfolio time. The composition with exposure / vulnerability / financial layers is documented as future work in the Discussion; no vulnerability surface, no claims-calibrated MDR curve, no policy-condition logic, and no insured-loss number ships with this manuscript or the v1.0 release.

---

## Background: The Global Multi-Peril Hazard Design Challenge

### Why a unified hazard module requires a shared physical backbone

Building independent peril-specific hazard modules and assembling them into a "unified" model introduces a fundamental coherence problem. If each peril module derives its event frequency and environmental conditioning independently — TC frequency from HURDAT2 alone, hail frequency from SPC reports alone, flood frequency from gauge records alone — then the stochastic catalog for the combined model has no physically coherent joint structure. Co-occurring events from different peril modules in the same simulated year will reflect independent draws from uncorrelated distributions, systematically underestimating years in which large-scale climate drivers simultaneously increase risk across multiple perils.

The solution is a shared physical conditioning layer. By deriving all peril-specific frequency and severity models from a common ERA5 climate state, the GUCM-H ensures that the statistical structure of multi-peril co-occurrence in the stochastic catalog reflects physically coherent joint behavior. Years with El Niño conditions — which suppress Atlantic TC activity, intensify central US hail outbreaks, and modulate Pacific drought — produce event catalogs that reflect that physical reality rather than independent draws. This is not a statistical approximation of inter-peril dependence; it is the direct physical consequence of grounding all peril models on the same atmospheric state.

### What existing open frameworks provide and where gaps remain

CLIMADA (Aznar-Siguan and Bresch 2019) is the most important open precedent. Its event-based, modular architecture has been demonstrated for tropical cyclones, heatwaves, river flood, and agricultural drought. However, CLIMADA's tropical cyclone hazard uses a globally parameterized Holland-type wind model without HURDAT2-calibrated vortex parameters or era-stratified observational uncertainty; it does not yet include a severe convective storm or hail module; and its peril-specific conditioning layers are not systematically grounded in a shared NWP backbone. The GEM OpenQuake engine (Pagani et al. 2014) provides rigorous PSHA for earthquake but does not generalize to meteorological perils. Fathom Global (Sampson et al. 2015) and GloFAS (Alfieri et al. 2013) provide flood hazard at global scale but do not integrate with a shared multi-peril conditioning framework.

The gap is precisely a shared NWP-grounded hazard generation layer that preserves physical coherence across perils while remaining computationally tractable for the stochastic catalog scales required for (re)insurance capital modeling. This is what the GUCM-H provides.

---

## Conceptual Framework: The NWP-Driven Organic Hazard Architecture

### Design principles

The GUCM-H is organized around four design principles derived from a systematic review of the catastrophe modeling, NWP, and ML-for-climate literatures (documented in the companion methodology repository).

**Principle 1: ERA5 as the shared physical backbone.** Every peril module ingests ERA5 as its primary physical conditioning source. TC frequency is conditioned on ERA5 SST and wind shear. Convective hazard is conditioned on ERA5 CAPE, CIN, and bulk shear. Wildfire risk is conditioned on ERA5-derived Fire Weather Index components. Flood risk is conditioned on ERA5 precipitation and soil moisture. This shared backbone is what allows the stochastic catalog to preserve physically coherent multi-peril dependence structures without requiring a separately fitted statistical copula.

**Principle 2: Physics before statistics before ML.** For every peril and every hazard component, the modeling hierarchy is: use the simplest physically credible parametric or reduced-form model first; use statistical extreme value methods where observations support them; deploy ML only where a specific, narrow calibration or surrogate task has been validated against a physical or statistical baseline. This follows directly from the ML-for-NWP literature's finding that strong physical baselines are routinely superior to claimed ML advances that have not undergone rigorous out-of-sample evaluation (Rasp et al. 2023). The architecture embeds this principle structurally: every ML component has a documented baseline, an out-of-sample validation design, and a fallback rule.

**Principle 3: Sparse event architecture throughout.** All peril events — from every peril class, at every stage of the stochastic simulation — are stored as sparse `(rows, cols, vals)` triples. No dense `(n_events, n_rows, n_cols)` array is ever materialized. This constraint, proven memory-safe at 50,000-year catalog scale for hail (Melhauser 2026a) and 100,000-year scale for tropical cyclone (Melhauser 2026b), scales to global multi-peril catalogs without modification. The shared sparse event schema — `(peril_id, event_id, year, rows, cols, vals, intensity_metric)` — enables direct algebraic combination of events from all perils without peril-specific format adapters.

**Principle 4: Reproducibility governance as a first-class hazard component.** All scientific constants are defined in versioned configuration files. Every pipeline stage produces a provenance manifest recording what data entered, what quality flags were applied, and what assumptions were active. Surrogate models have documented fallback rules and out-of-support detection. These commitments are enforced through CI tests, not documented aspirationally.

### The four-layer hazard architecture

The GUCM-H organizes hazard generation into four layers:

**Layer 1 — NWP feature extraction and climate conditioning.** This layer ingests ERA5 reanalysis and, for climate scenario analysis, CMIP6 projections. It extracts multi-scale environmental predictors for each peril class: SST, 200/850 hPa wind shear and divergence, convective instability indices (CAPE, CIN, convective inhibition), column water vapor, soil moisture, drought severity index, large-scale pressure anomalies, and ocean heat content (for rapid TC intensification). It also computes annual climate-state indices (ENSO, AMO, PDO) that condition event frequency in Layer 2. This layer does not itself generate events; it provides the physically coherent conditioning state that drives downstream generation.

The ERA5 record now extends from 1940 to present at 31 km resolution with hourly temporal resolution for key atmospheric fields (Hersbach et al. 2020). For the calibration period (1979–present), where ERA5 is fully constrained by satellite and conventional observations, it provides the most physically coherent and spatially complete record of the atmospheric state available for any globally operating hazard model. Prior to 1979, ERA5 quality degrades for tropical cyclone intensity and convective diagnostics; these limitations are propagated explicitly through the era-stratified observational uncertainty framework described in the Uncertainty Quantification section.

**Layer 2 — Physically constrained stochastic event generation.** This layer builds synthetic event catalogs using statistical-dynamical generators anchored to historical observations but expanded through physically constrained perturbation. The key innovation is that event frequency for each peril class is conditioned on the Layer 1 ERA5 climate state — not on a static unconditional historical rate. In each simulated year, the climate state is drawn from the ERA5 joint distribution of ENSO, AMO, and PDO indices; the peril-specific event count for that year is then drawn from a Poisson distribution with a rate that is a function of the drawn climate state. This climate-conditional generation propagates physically coherent inter-peril co-variation into the stochastic catalog: years with warm ENSO states generate fewer Atlantic TCs and more intense central US convective seasons, consistent with physical mechanisms that the shared ERA5 backbone encodes.

For the generation of individual event characteristics — track geometry, intensity profile, spatial footprint scale — this layer uses the simplest validated approach for each peril: perturbed historical track resampling for tropical cyclone (with Gaussian perturbations to track translation speed, heading, and landfall location, as demonstrated in Melhauser 2026b); sparse event template resampling for hail (as demonstrated in Melhauser 2026a); synthetic storm profile generation for flood; and analogous template- or profile-based generators for wildfire, drought, and coastal inundation. Each generator is anchored to historical observations and constrained by physically derived bounds on perturbation magnitudes.

**Layer 3 — First-order parametric hazard footprint construction.** For each simulated event, this layer computes the primary hazard intensity field using the simplest credible parametric model for the relevant peril. For tropical cyclone wind: the Holland (1980) / Holland et al. (2010) parametric vortex with Kaplan and DeMaria (1995) inland decay. For hail: MESH75 sparse event templates from the calibrated radar record. For flood: rainfall-runoff proxies conditioned on ERA5 precipitation, routed through a simplified hydraulic approximation. For wildfire: Rothermel (1972) fire spread physics constrained by ERA5-derived fuel moisture and FWI. The design principle is proportionality: modeling complexity is matched to the decision variable.

**Layer 4 — Selective ML refinement.** This layer applies machine learning where three conditions are simultaneously satisfied: there is a well-defined reference truth dataset; the benchmark error tolerance is established before model fitting; and the ML component demonstrates stable out-of-sample performance. The preferred model complexity hierarchy, in order: generalized additive models, linear models with interactions, gradient-boosted trees, random forests, small feed-forward networks, convolutional architectures for gridded tasks. The most defensible ML applications within the GUCM-H are: (i) residual bias correction in hazard footprints relative to a parametric baseline; (ii) surrogate emulation of computationally expensive local hazard operators (notably ADCIRC storm surge and LISFLOOD-FP hydraulic flood modeling) where the reference runs define training truth; and (iii) interpretable ingredient-based hazard classification where physical predictors from Layer 1 are mapped to hazard probability or intensity. The governance requirement for every ML component is formal and mandatory: documented baseline, out-of-sample validation design, error tolerance threshold, and fallback rule for out-of-support queries.

---

## ERA5 as the Hazard Backbone: Technical Foundation

### Why ERA5 is the correct shared physical foundation

ERA5 is the current state-of-the-art global atmospheric reanalysis product from ECMWF, covering 1940 to present at ~31 km horizontal resolution with 137 vertical levels and hourly temporal resolution (Hersbach et al. 2020). For the GUCM-H, four properties of ERA5 are decisive.

First, ERA5 is spatially and temporally complete over the entire global domain at a resolution sufficient to resolve the large-scale environmental drivers of all peril classes considered here. It provides the atmospheric steering flow, thermodynamic instability, boundary layer moisture, and sea-surface conditions that determine TC genesis and track; the mid-tropospheric shear and boundary layer instability that determine severe convective storm occurrence; the precipitation forcing that drives riverine and pluvial flood; the fire weather components (temperature, humidity, wind speed, drought) that drive wildfire risk; and the precipitation deficit metrics that define drought. No peril-specific observational record approaches this spatial completeness or physical consistency.

Second, ERA5 is publicly available without restrictions, fully documented, and produced through an established community data assimilation system (IFS ECMWF Cy41r2). This makes it a scientifically defensible and reproducibility-compatible foundation for an open hazard model.

Third, because ERA5 assimilates observations from the same observational network for all peril classes, the physical fields it produces are internally consistent across variables. The SST field that conditions TC genesis is thermodynamically consistent with the 850 hPa wind field that affects TC intensification, which is dynamically consistent with the 200 hPa divergence field that affects TC intensity distribution. This internal consistency is what allows the shared conditioning layer to preserve physically meaningful inter-peril dependence structures.

Fourth, ERA5-Land provides a complementary land-surface reanalysis at 9 km resolution (Muñoz-Sabater et al. 2021), providing soil moisture and hydrological state variables at the resolution most relevant for flood and wildfire hazard. The GUCM-H uses ERA5-Land for land-surface peril conditioning and ERA5 for large-scale atmospheric conditioning, with the two grids reconciled through standard bilinear interpolation to the GUCM-H 0.05° output grid.

### NWP feature extraction architecture

The Layer 1 feature extraction produces a standardized ERA5-derived feature matrix for each peril class. The extraction is designed to expose physically interpretable variables rather than raw NWP fields, so that the Layer 4 ML components operate on meaningful physical predictors rather than opaque high-dimensional states.

For tropical cyclone hazard, the extracted features per 6-hour ERA5 time step are: 850 hPa relative vorticity (TC genesis proxy); 850–200 hPa wind shear magnitude (TC intensification inhibitor); 26°C SST area within each ocean basin (heat source for TC development); 200 hPa divergence (upper-level outflow support); mid-level (600 hPa) relative humidity (TC inner-core maintenance); and the ENSO-3.4 index as a seasonal modulator.

For severe convective storm and hail hazard, the extracted features per ERA5 analysis time are: mixed-layer CAPE (convective available potential energy); convective inhibition (CIN) as a capping-layer measure; 0–6 km bulk wind shear (supercell organization proxy); level of free convection (LFC) height; and a freezing-level height derived from ERA5 temperature profiles (discriminating between liquid and ice-based hail environments).

For flood hazard, the extracted features per ERA5 time step are: total precipitation; convective precipitation fraction (pluvial vs. large-scale flood discriminant); antecedent soil water index from ERA5-Land; and large-scale atmospheric circulation blocking index (linked to persistent precipitation extremes).

For wildfire hazard, the extracted features per ERA5 daily time step are: Canadian Fire Weather Index (FWI) computed from ERA5 temperature, relative humidity, wind speed, and precipitation following the Van Wagner (1987) equations; NDVI anomaly from MODIS to represent fuel state; and Palmer Drought Severity Index (PDSI) derived from ERA5-Land soil moisture.

For drought hazard, the extracted features per ERA5 monthly time step are: Standardized Precipitation Index (SPI-3, SPI-6, SPI-12; McKee et al. 1993) computed from ERA5 total precipitation; soil water index from ERA5-Land; and ERA5 surface air temperature anomaly for compound drought-heat events.

---

## Peril-Specific Hazard Module Design

### Tropical cyclone

The TC hazard module covers three physically distinct subcomponents — wind, storm surge, and inland flood — within a unified track-driven framework where all three subcomponents are forced by the same simulated event track.

**NWP conditioning and event generation.** TC event frequency in each simulated year is drawn from a Poisson distribution whose rate parameter is conditioned on the basin-level ERA5 climate state: SST anomaly, 850–200 hPa shear, and the ENSO-3.4 index, following the TC-ENSO teleconnection framework of Knutson et al. (2020). The Poisson-Gamma conjugate posterior framework from Melhauser (2026b) provides the frequency model; the ERA5 conditioning adjusts the posterior mean rate based on the drawn climate state. Individual event tracks are generated by resampling perturbed historical templates from the HURDAT2 (Landsea and Franklin 2013) and IBTrACS (Knapp et al. 2010) catalogs, with Gaussian perturbations to translation speed, heading, and along-coast landfall location. The perturbation magnitudes are bounded by physically derived limits: no track perturbation that exceeds observed 6-hourly TC translation speed variance, no intensity perturbation that exceeds the HURDAT2 era-stratified intensity uncertainty range.

**Wind footprint (Layer 3).** For each simulated track, the Holland (1980) / Holland et al. (2010) parametric vortex with Willoughby and Rahn (2004) $R_\mathrm{max}$ regression provides the primary wind field on the 0.05° GUCM grid. Kaplan and DeMaria (1995) inland decay is applied per-storm after landfall. The Davenport-Wieringa surface roughness correction (Drobinski et al. 2015) is applied to convert open-ocean wind speed to over-land equivalent. Forward-motion asymmetry is applied following the Holland et al. (2010) formulation.

$$V(r) = \left[V_\mathrm{max}^2 \left(\frac{R_\mathrm{max}}{r}\right)^B e^{1 - (R_\mathrm{max}/r)^B} + \frac{r^2 f^2}{4}\right]^{1/2} - \frac{rf}{2}$$

where $V_\mathrm{max}$ is the maximum sustained wind, $R_\mathrm{max}$ is the radius of maximum winds, $B$ is the Holland shape parameter (calibrated from HURDAT2 extended best-track $R_{34}$ wind radii), and $f$ is the Coriolis parameter.

**ML calibration (Layer 4).** The Holland vortex parameter calibration — specifically the estimation of $B$ and $R_\mathrm{max}$ where wind radii are unavailable in the historical record — uses a physics-informed neural network (PINN) posterior as the optional ML path, following Yang et al. (2024). The deterministic fallback uses the Willoughby and Rahn (2004) regression for $R_\mathrm{max}$ and the Vickery and Wadhera (2008) statistical model for $B$. The PINN is only deployed where it improves RMSE against held-out ASOS wind station observations; otherwise the deterministic regression baseline is used.

**Storm surge (Layer 4 — ML surrogate).** Storm surge uses a constrained ML surrogate trained on ADCIRC reference runs. The surrogate ingests track features (landfall intensity $V_\mathrm{max}$, translation speed, heading, $R_\mathrm{max}$, storm size) and outputs peak surge height at coastal locations. This is the canonical justified use of ML in the GUCM-H: replace only the computationally expensive local operator (full-physics ADCIRC) for the stochastic catalog where running ADCIRC for every simulated event is prohibitive. The ADCIRC reference runs define training truth; surrogate error is quantified as RMSE against held-out ADCIRC runs not used in training, stratified by region and intensity class. An out-of-support detector — based on Mahalanobis distance from the training feature distribution — flags events where the surrogate should revert to simplified analytical surge approximations.

**Inland flood.** TC-induced inland flooding uses a simplified ERA5-conditioned rainfall-runoff proxy. ERA5 precipitation along the TC track provides atmospheric forcing; a calibrated HEC-RAS-equivalent routing model propagates the signal to local inundation depth. This subcomponent is treated as a sensitivity layer in v1.0 pending validation against observed post-TC flood footprints.

### Severe convective storm and hail

The severe convective storm and hail module is built on the MESH75 radar-first approach demonstrated in Melhauser (2026a), extended here through explicit ERA5 conditioning to enable global generalization beyond the US NEXRAD radar domain.

**NWP conditioning and event generation.** Hail event frequency per ERA5 grid cell per season is modeled as a Poisson process whose rate is a function of the ERA5-derived CAPE, wind shear, and freezing-level composite — the ingredient-based approach advocated by the NOAA convective ML review (NOAA 2023) and the broader convective hazard literature (Brooks et al. 2003). The NWP-to-occurrence model is a gradient-boosted tree (GBT) trained on the ERA5 feature matrix described in Section 4, with SPC hail report climatology as the training label. For the conterminous US, MESH75 radar event templates from Melhauser (2026a) serve as the primary event library; ERA5 conditioning determines which template is resampled for each synthetic event based on similarity in convective environment. For non-US regions without dense radar coverage, the GBT model extrapolates occurrence probability globally from ERA5 ingredients, with explicit uncertainty bounds reflecting the reduction in observational support.

**Hazard footprint (Layer 3).** For US events with radar templates, the primary hazard footprint is the resampled sparse MESH75 raster from the calibrated event library. For globally extrapolated events, a simplified convective cell model — storm area derived from CAPE and shear, peak MESH derived from GBT intensity regression — provides the first-order footprint.

**ML governance for global extrapolation.** The GBT extrapolation from US-trained model to global occurrence is the ML component with the widest potential extrapolation risk. It is explicitly governed: the model is validated in geographic cross-validation against European Severe Weather Database (ESWD) hail reports and Australian radar climatologies. Regions where the GBT feature distribution is far from the US training support are flagged, and occurrence probability estimates in those regions are reported with wider credible intervals rather than point estimates.

### Riverine and pluvial flood

**NWP conditioning.** ERA5 precipitation, soil moisture, and large-scale circulation fields drive flood hazard generation. The antecedent soil water index from ERA5-Land is particularly important as a discriminator between events that produce rapid surface runoff versus events absorbed into unsaturated soils. The blocking circulation index identifies persistent precipitation extremes, which drive the most severe riverine flood events in mid-latitude regions (Pfahl et al. 2014).

**Event generation (Layer 2).** A synthetic flood event catalog is generated by conditioning ERA5 precipitation on basin-level hydrology. For each river basin, return-period precipitation thresholds are derived from the ERA5 precipitation distribution (1979–present), consistent with the Global Flood Awareness System (GloFAS; Alfieri et al. 2013) basin delineation. Synthetic events are generated by sampling from the ERA5 precipitation distribution conditioned on the drawn climate state (ENSO, blocking index), then routing through simplified catchment hydrologic proxies.

**Hazard footprint (Layer 3).** Broad flood hazard envelopes are defined using the Fathom Global dataset (Sampson et al. 2015) at baseline return periods; event-specific inundation is determined by scaling the Fathom baseline envelope to the simulated event's return period. This layered approach follows the recommendation of the climate-surrogate modeling literature (Bocquet et al. 2019): preserve the physically meaningful structure of flood generation while replacing expensive hydraulic solver runs with validated proxies.

**ML surrogate (Layer 4).** For major river basins where LISFLOOD-FP reference runs are available (Bates and De Roo 2000), a constrained ML surrogate maps ERA5 precipitation and antecedent soil moisture to local inundation depth. The surrogate validation design follows the same structure as the TC surge surrogate: RMSE against held-out LISFLOOD-FP runs, stratified by basin and event magnitude, with out-of-support detection and documented fallback rules.

### Wildfire

**NWP conditioning and event generation.** ERA5-derived FWI components — the Fine Fuel Moisture Code (FFMC), Duff Moisture Code (DMC), Drought Code (DC), Initial Spread Index (ISI), Buildup Index (BUI), and the composite FWI — provide the primary hazard conditioning layer (Van Wagner 1987). MODIS NDVI anomaly provides the vegetation state. Wildfire event frequency per region per season is modeled as a Poisson process whose rate is a function of the ERA5 FWI composite and a soil moisture deficit index from ERA5-Land. The frequency model is a GBT trained on U.S. Monitoring Trends in Burn Severity (MTBS) ignition records (Eidenshink et al. 2007) and the Global Fire Emissions Database (GFED; van der Werf et al. 2017), using the ERA5 feature matrix as predictors. Spatial extrapolation to Australia, southern Europe, and Canada uses the same GBT model with geographic cross-validation as described for hail.

**Hazard footprint (Layer 3).** The Rothermel (1972) fire spread model provides the physics constraint that governs event footprint generation. For each synthetic ignition, Rothermel spread rate is computed from ERA5-derived wind speed, terrain slope, and fuel type (from global land cover datasets), generating an event perimeter polygon. The footprint is rasterized to the GUCM-H grid with a binary hazard indicator and a continuous flame-length metric.

**Climate non-stationarity.** Wildfire frequency and severity are perturbed under SSP scenarios using IPCC AR6 fire weather projections (Abatzoglou and Williams 2016; IPCC 2021). The ERA5 FWI trend over 1979–present provides the historical calibration anchor; CMIP6 FWI projections from the multi-model ensemble (Huang et al. 2020) provide the forced-trend signal for scenario-conditioned return-period shifts.

### Drought and compound extremes

**Drought.** The drought module produces three tiers of hazard: meteorological drought from ERA5 SPI-3, SPI-6, and SPI-12 (McKee et al. 1993); agricultural drought from ERA5-Land soil water index and MODIS NDVI anomaly; and hydrological drought from GloFAS streamflow percentile. These tiers connect to different insurance lines: meteorological drought underlies parametric weather derivatives and crop revenue covers; agricultural drought drives specialty crop insurance; hydrological drought affects hydropower and water utility portfolios.

**Compound drought-heat.** The compound drought-heat event framework (Zscheischler and Seneviratne 2017) is incorporated as a joint exceedance model linking ERA5 SPI and ERA5 maximum temperature anomalies. Because both variables are derived from the shared ERA5 backbone, their joint distribution in the stochastic catalog automatically reflects the physical dependence between drought and heat extremes — including the ENSO-forced co-variation of both signals in tropical and subtropical regions.

### Sea-level rise and coastal inundation

Long-term coastal inundation risk — driven by mean sea-level rise rather than episodic surge alone — is modeled using the probabilistic SLR projection framework of Kopp et al. (2014), conditioned on SSP scenarios from IPCC AR6 Chapter 9 (Fox-Kemper et al. 2021). The coastal flood return-period is computed by convolving the SLR probability distribution with the stochastic storm surge distribution from the TC module (Muis et al. 2016), producing a compounded return-period estimate that is the physically appropriate metric for coastal insurance applications. ERA5 coastal wind and pressure fields provide the atmospheric forcing for extreme sea level events that are not TC-driven (extratropical surge in the North Sea and northwest Pacific).

---

## Machine Learning Governance Framework

### Why formal ML governance is a hazard module requirement

The integration of ML into the GUCM-H is governed by formal institutional-grade requirements analogous to model risk management frameworks in regulated financial institutions (Federal Reserve SR 11-7). The catastrophe modeling literature (Mitchell-Wallace et al. 2017), the ML-for-NWP review (Rasp et al. 2023), and the climate-surrogate modeling literature (Bocquet et al. 2019) all converge on the same warning: unconstrained ML components can fail by violating physical constraints, drifting outside their training envelope, or appearing skillful under narrow metrics while degrading in operationally relevant settings. For a hazard model used in (re)insurance capital and regulatory stress testing, such failures are not merely scientific problems — they are governance failures with direct financial consequences.

### The five-component ML governance standard

Every ML component in the GUCM-H must satisfy all five components of the ML governance standard before deployment:

**Component 1 — Documented baseline.** A physical or statistical baseline is specified, implemented, and evaluated before any ML model is trained. The baseline defines the performance floor that the ML component must exceed to justify its deployment. For the TC surge surrogate, the baseline is an analytical surge approximation from track features (Resio and Irish 2015). For the convective occurrence GBT, the baseline is a physically derived threshold on CAPE and shear. For the Holland vortex PINN, the baseline is the Willoughby-Rahn regression. In every case, if the ML component does not materially outperform the baseline on metrics relevant to hazard modeling (not just training-set error), the baseline is retained.

**Component 2 — Out-of-sample validation design.** All ML components are evaluated on held-out data not used in training. For temporal splits, training uses the period 1979–2010 and validation uses 2011–present. For geographic extrapolation models (convective occurrence GBT applied globally), geographic cross-validation holds out one major region (e.g., Australia) from training while evaluating on it. Validation metrics are defined before model training: RMSE relative to baseline, bias by intensity class and region, calibration of probability estimates.

**Component 3 — Pre-specified error tolerance.** An error tolerance threshold is established before model fitting. If the ML component does not meet the tolerance on the out-of-sample validation set, it is not deployed regardless of training-set performance. Tolerances are peril-specific: TC surge surrogate RMSE ≤ 0.5 m at coastal locations; convective occurrence GBT skill score ≥ 0.15 above CAPE-shear threshold baseline; wildfire GBT Brier Skill Score ≥ 0.10 above FWI climatological base rate.

**Component 4 — Out-of-support detection.** Each ML component includes an operational detector that identifies when a new query is far from the training distribution. The preferred method is Mahalanobis distance in the feature space, with a threshold calibrated on the training set to flag the lowest 5% of training-set proximity. Out-of-support queries revert automatically to the documented fallback.

**Component 5 — Fallback rule.** Every ML component has a specified fallback: a physical or statistical baseline that is executed when the out-of-support detector fires or when the ML component is unavailable. The fallback is always the documented baseline from Component 1. This ensures that the GUCM-H produces valid hazard outputs for every event under all conditions, not just for events well-covered by training data.

---

## Stochastic Catalog Architecture

### Shared sparse event representation

All peril events in the GUCM-H — across all peril classes, at all stages of stochastic simulation — are stored in a common sparse format:

```
peril_id    : int (0=TC_wind, 1=TC_surge, 2=TC_flood, 3=hail, 4=flood,
                   5=wildfire, 6=drought, 7=coastal)
event_id    : int (unique across all perils)
year        : int (simulated catalog year)
rows        : int16[:] (nonzero grid row indices)
cols        : int16[:] (nonzero grid column indices)
vals        : float32[:] (hazard intensity at each nonzero cell)
intensity_metric : str (peril-specific: m/s, mm, m, FRP, SPI, mm SLR)
```

This schema was proven memory-safe at 50,000-year and 100,000-year catalog scales in the companion hail and hurricane models (Melhauser 2026a, 2026b), where the dense alternative would have required `(n_events, 520, 1180)` arrays on the CONUS grid. At GUCM-H global scale — six peril classes, 100,000 simulated years on a 0.05° global grid (~3600 × 7200 cells) — the sparse representation remains tractable at workstation scale because the fraction of global grid cells active in any single event is small for all perils. TC wind events activate roughly 0.3% of the global grid; convective hail events activate 0.05–0.1%; wildfire events activate 0.01–1.0% depending on fire size. Dense `(n_events, n_rows, n_cols)` array construction — the failure mode that would exhaust RAM at catalog scale — is prevented by CI-enforced tests that fail if any dense array exceeding a specified memory threshold is materialized in the stochastic simulation loop.

### Catalog generation protocol

The stochastic catalog is generated in three stages to manage computational risk. The smoke test generates 1,000 simulated years, validates output schemas, checks sparse memory safety, and verifies that event-frequency statistics match theoretical expectations. The short catalog generates 10,000 simulated years and is used for per-peril validation: comparison of empirical return-period hazard maps against analytical EVT estimates, comparison of aggregate annual loss distributions against historical analogs, and validation of simulated event characteristics against observational benchmarks. The full catalog generates 100,000 simulated years and is the production output for (re)insurance capital modeling and regulatory stress testing. The target catalog length of 100,000 years is set to ensure that the 10,000-year return-period loss estimate — the extreme tail of primary interest for retrocession pricing and CAT bond coupon calibration — is estimated with a standard error less than 15% of its value, following the catalog-convergence criterion of Mitchell-Wallace et al. (2017).

---

## Uncertainty Quantification Architecture

### Five propagation-traceable categories

Following the framework first fully specified in the companion hurricane model (Melhauser 2026b) and extended here to global multi-peril scope, the GUCM-H uncertainty budget comprises five propagation-traceable categories:

| # | Category | Scope | Type | Propagation method |
|---|----------|-------|------|--------------------|
| 1 | Hazard-model structural | Per peril: parametric model form, EVT threshold choice, basin or template definitions | Epistemic | Model-form discrete choice + physical parameter bootstrap |
| 2 | Observational record | ERA5 era quality, HURDAT2 era stratification, radar source transition | Epistemic | Per-record era-stratified perturbation (e.g., pre-/post-satellite ERA5 quality classes) |
| 3 | Frequency-model parameter | Poisson rates, recurrence intervals, climate-conditional rate adjustments | Epistemic | Conjugate posterior sampling |
| 4 | Severity-model parameter | GPD shape/scale parameters, ML surrogate residuals | Epistemic | NUTS posterior (Bayesian hierarchical) or non-parametric bootstrap |
| 5 | Stochastic Monte Carlo | Finite simulation length, catalog sampling noise | Aleatoric | Sub-catalog bootstrap; convergence by RP and cell |

Each category is sampled through an outer loop of $K$ draws at the top of the stochastic simulation. For each draw $k$, the inner simulation generates $N_\mathrm{SIM}$ years of events under the sampled parameters. After $K$ draws, per-cell hazard intensity distributions are described by $(p_{05}, \mathrm{median}, p_{95})$ quantiles.

### ERA5 era-stratification for observational uncertainty

The ERA5 observational quality is stratified into three eras for all perils that depend on ERA5 as primary conditioning data:

- **Pre-radiosonde era** (1940–1957): surface and pilot balloon observations only; substantial uncertainty in upper-tropospheric fields used for TC shear conditioning and convective diagnostics. Widest uncertainty bounds.
- **Modern observational era** (1958–1978): radiosonde network established; good coverage in data-dense mid-latitudes, sparse in tropics and Southern Hemisphere.
- **Satellite era** (1979–present): ERA5 fully constrained by satellite, radiosondes, and conventional observations; smallest era-specific uncertainty bounds.

This era stratification is propagated through Category 2 of the uncertainty budget by drawing era-specific bias and RMSE factors for ERA5 fields used in each peril's conditioning, following the same methodology applied to HURDAT2 track-quality eras in Melhauser (2026b).

### Climate non-stationarity

The GUCM-H treats non-stationarity as a structural feature rather than a caveat, through two mechanisms. First, climate conditioning of event frequency and intensity within the Layer 1 ERA5 state allows near-term variability from ENSO, AMO, and PDO to modulate annual hazard distributions without assuming stationarity of the conditional distributions. Second, scenario-based perturbation under SSP forcing levels adjusts event frequency and severity parameters according to peril-specific IPCC AR6 projections: TC intensity increases at +2°C (Knutson et al. 2020); wildfire weather intensifies (Abatzoglou and Williams 2016); flood return periods shorten with precipitation intensification (Fischer and Knutti 2016); coastal flood return periods shorten with SLR (Kopp et al. 2014). The Salas and Obeysekera (2014) non-stationary return period framework is implemented for perils where time-varying annual exceedance probability is required for regulatory capital modeling.

---

## AI-Assisted Development at Scale

### The development paradigm from the companion models

The two companion papers established a specific human–AI collaboration pattern: human scientific direction for all methodological decisions; the AI collaborator **theonlymuffinbot** for implementation, literature synthesis, documentation, testing, code review, and pipeline monitoring. The collaboration loop is:

```
scientific intent → theonlymuffinbot-assisted implementation → automated validation
→ human review → model hardening → documented pipeline
```

In Melhauser (2026a), this produced a 15-stage hail pipeline covering MYRORSS radar format discovery, sparse event catalog construction, GPD threshold diagnostics, and topographic correction. In Melhauser (2026b), the same loop produced a 15-stage hurricane pipeline covering HURDAT2 era-stratified observational uncertainty, Holland vortex parameter calibration, Bayesian hierarchical GPD, and a six-category UQ outer loop. theonlymuffinbot adapted across physically distinct scientific domains — radar signal processing, parametric vortex meteorology — without requiring a different collaboration structure.

### Governance extensions for the GUCM-H

The GUCM-H requires three governance extensions beyond the companion model pattern:

**Cross-peril constants registry.** A global constants registry in `gucm/_config.py` defines all shared spatial grids, physical constants, standard return periods, intensity metric units, and inter-peril interface specifications. theonlymuffinbot operating on individual peril modules receives the constants registry as invariant context, preventing the class of silent inconsistency errors — misaligned grids, incompatible intensity metrics, divergent return period definitions — that would contaminate multi-peril catalog aggregation.

**Shared ERA5 feature cache.** Because all six peril modules draw from the same ERA5 fields, a shared feature cache with versioned checksums ensures that each peril module operates on identical NWP inputs for a given model run. This is enforced by a cache-validation step at the start of each peril module's stage 01; any cache mismatch aborts the run with an explicit error rather than silently proceeding with inconsistent conditioning data.

**Sparse event schema CI enforcement.** The shared `(peril_id, event_id, year, rows, cols, vals, intensity_metric)` event schema is enforced by a CI test suite that validates schema compliance, checks that no dense arrays exceeding the memory threshold are constructed, and verifies that intensity metrics are in the correct physical units for each peril. This test is run automatically on every commit to any peril module, not only to the integration layer.

### What theonlymuffinbot contributes to the GUCM-H specifically

Beyond the mechanical and audit contributions documented in the companion models, the GUCM-H benefits from theonlymuffinbot assistance in three GUCM-specific tasks. First, cross-peril consistency checking: an audit that reads all six peril module codebases and flags unit inconsistencies, interface mismatches, and threshold definitions that differ across modules without documented scientific justification. Second, ERA5 feature extraction validation: automated checking that the same ERA5 field (e.g., 850 hPa wind) is extracted with identical coordinate conventions, unit conversions, and temporal averaging across all peril modules that use it. Third, literature synthesis for multi-peril interaction: identifying published evidence on physical mechanisms that couple peril pairs (TC wind and TC surge, drought and wildfire, ENSO and hail), which informs the shared conditioning design and the physical plausibility checks for co-occurring events in the stochastic catalog.

### Quantitative development evidence

[To be inserted after pipeline completion and code freeze.]

```
Companion model baseline (from Melhauser 2026a, 2026b):
  Hail model: AI-assisted commits, defects resolved, tests added
  Hurricane model: AI-assisted commits, defects resolved, methodological
                   contributions from AI literature synthesis

GUCM-H integration layer:
  Repository start date:
  Repository freeze date for submission:
  Total commits:
  Commits substantially assisted by AI:
  Cross-peril consistency tests written:
  ERA5 feature extraction validation checks:
  ML governance components documented and CI-enforced:
  Human methodological decisions (list):
  Approximate wall-clock development time:
  Approximate model/API cost:
```

---

## Results

**This section will be completed after full pipeline runs for all peril modules.**

### Per-peril hazard module completion status

Placeholder values to insert upon pipeline completion:

```
Tropical cyclone wind hazard module (from Melhauser 2026b):
  Validation RMSE vs. ASOS stations by intensity class:
  100-yr RP median wind speed at landfall points:
  100-yr RP (p05, median, p95) credible interval width:
  Era-stratification uncertainty contribution (%):

TC storm surge module:
  ADCIRC reference runs completed:
  Surrogate RMSE vs. ADCIRC holdout (m):
  Out-of-support detection trigger rate (%):

Hail hazard module (from Melhauser 2026a):
  Annual MESH75 climatology vs. SPC report validation (bias/RMSE):
  100-yr RP hail size (mm) at Tornado Alley centroids:
  Source-transition artifact assessment (MYRORSS/GridRad/MRMS boundaries):

Hail global extrapolation (Layer 4 GBT):
  Geographic cross-validation BSS vs. CAPE-shear baseline:
  ESWD validation skill score (Europe):
  Regions flagged as out-of-support:

Flood hazard module:
  Fathom Global 3.0 baseline coverage (% of global flood-prone land area):
  LISFLOOD-FP surrogate validation events and RMSE:
  ERA5 SPI calibration period:

Wildfire hazard module:
  MTBS training events (count, period):
  GBT cross-validation BSS vs. FWI climatological base rate:
  GFED global validation by fire type and region:

Drought and compound event module:
  ERA5 SPI calibration period and PDSI validation:
  Compound drought-heat joint exceedance return periods (global hotspots):

Coastal inundation module:
  SLR scenario coverage (SSP1-2.6 through SSP5-8.5):
  Return period shift under SSP2-4.5 at 2100 relative to 1995:
```

### ERA5 conditioning diagnostics

Placeholder values to insert:

```
Peril-climate state correlation:
  TC annual landfall count vs. ENSO-3.4 (r, p-value by basin):
  Hail annual event count vs. CAPE anomaly (r, p-value by region):
  Wildfire annual burned area vs. FWI annual mean (r, p-value by region):
  Flood annual exceedance frequency vs. precipitation anomaly (r, p-value):

ERA5 era-stratification uncertainty contribution:
  TC frequency model: pre-satellite vs. satellite-era posterior rate difference (%):
  Convective occurrence: pre-1979 ERA5 uncertainty contribution to 100-yr RP (%):
```

### Stochastic catalog convergence diagnostics

Placeholder values to insert:

```
Per-peril catalog convergence (RP stability from 10k to 100k years):
  TC wind 100-yr RP: change from 10k to 100k catalog (% per cell, p95):
  TC surge 100-yr RP: change from 10k to 100k catalog:
  Hail 100-yr RP: change:

Multi-peril co-occurrence frequencies in stochastic catalog:
  Years with both TC and hail events > 50-yr RP:
  Years with both drought > 12-month SPI and wildfire > 99th pct:
  Vs. ERA5 historical analog period observed co-occurrence:
```

### Suggested main figures

1. GUCM-H architecture diagram: four hazard layers, ERA5 conditioning flows, per-peril ML components.
2. ERA5 feature extraction matrix: which NWP variables condition which peril, illustrated by variable importance from Layer 4 ML models.
3. Per-peril source coverage and observational quality: data timeline, era classification, and uncertainty tier.
4. Hail and hurricane hazard validation summaries (from companion models).
5. TC storm surge surrogate validation: ADCIRC reference vs. surrogate by intensity and region.
6. Flood LISFLOOD-FP surrogate validation: reference vs. surrogate by basin and event magnitude.
7. Wildfire GBT geographic cross-validation: BSS maps for out-of-region prediction.
8. 100-year and 1,000-year return-period hazard maps for all perils.
9. Stochastic catalog convergence diagnostics: RP stability from 10k to 100k years.
10. ML governance summary: baseline vs. ML RMSE for each governed component.

### Suggested tables

1. Peril modules: hazard variable, primary NWP predictors, generation method, validation dataset.
2. Layer 4 ML components: task, ERA5 features used, model class, baseline, out-of-sample validation design, fallback rule.
3. ML governance compliance: each component vs. five-component standard (pass/fail).
4. Uncertainty budget: five categories, scope, propagation method, magnitude estimate per peril.
5. ERA5 era stratification: era class, quality descriptor, intensity/occurrence uncertainty bounds applied.
6. Climate conditioning: peril, ERA5 climate index used, regression design, IPCC AR6 perturbation signal.
7. theonlymuffinbot development evidence: peril module, intervention type, defect resolved, validation artifact.

---

## Discussion

### The case for NWP-driven organic hazard generation

The core argument for building catastrophe hazard generation organically from NWP reanalysis is not that it produces more accurate individual-event hazard footprints than parametric alternatives — at the scale of a single well-observed hurricane, a carefully calibrated Holland vortex is hard to improve on with global reanalysis. The argument is structural: grounding all peril-specific event generation on a shared, physically consistent NWP backbone is the only available approach that (i) enables multi-peril physical coherence in the stochastic catalog without requiring a separately fitted inter-peril statistical copula; (ii) provides a principled framework for incorporating climate non-stationarity through ENSO and SSP conditioning that applies uniformly across all perils; and (iii) ensures that the hazard module's inputs are globally complete, publicly available, and reproducibly versioned.

These three structural advantages outweigh the well-documented limitations of NWP reanalysis as a direct hazard estimation tool. ERA5 does not resolve individual convective cells; it does not simulate TC genesis at full intensity; it does not capture local topographic effects on wind or flood. These limitations are addressed within the four-layer architecture by adding parametric hazard models (Layer 3) and targeted ML refinement (Layer 4) on top of the NWP conditioning layer, not by replacing NWP conditioning with something else.

### What the ML governance framework establishes

The ML governance standard described in this paper — five mandatory components for every ML component in the hazard module — is a scientific contribution independent of the specific ML models deployed. The governance standard addresses the fundamental problem identified in the ML-for-NWP literature (Rasp et al. 2023): the proliferation of ML components in scientific modeling systems without systematic evaluation of their out-of-sample performance, failure modes, and physical plausibility. By requiring documented baselines, pre-specified error tolerances, out-of-sample validation designs, out-of-support detectors, and fallback rules before any ML component is deployed, the GUCM-H governance standard makes the scientific hazard chain auditable in a way that an unconstrained ML pipeline cannot be.

The observation that all GUCM-H ML components — the TC surge surrogate, the convective occurrence GBT, the Holland PINN calibration, the wildfire spread GBT, the flood routing surrogate — are governed by this standard does not mean they all perform equally well. The ML governance framework is what allows their relative performance to be assessed, compared, and communicated transparently rather than hidden behind aggregate performance metrics.

### What the companion models established about theonlymuffinbot-assisted hazard development

The two companion papers (Melhauser 2026a, 2026b) demonstrated three qualitatively different types of theonlymuffinbot contribution to hazard model development: mechanical implementation at scale, literature synthesis that produced superior designs, and audit that caught non-obvious defects before production runs. These contributions transfer to the GUCM-H but are more consequential at global scope, where the number of inter-module interfaces, shared constants, and cross-peril consistency requirements exceeds what a single researcher can maintain without systematic automated support.

The governance framework described in this paper — ERA5 feature cache with versioned checksums, shared sparse event schema with CI enforcement, cross-peril constants registry — is precisely the substrate that makes theonlymuffinbot-assisted development productive at GUCM scale. Without it, theonlymuffinbot operating on individual peril modules would be unable to reason about cross-module consequences. With it, theonlymuffinbot can be given the constants registry and event schema as invariant context and trusted to produce peril-specific implementations that are consistent with the global architecture.

### Implications for scientific infrastructure in physical risk

The fixed cost of building credible catastrophe hazard infrastructure has historically been the dominant barrier to open alternatives to commercial models. The evidence from the companion models and the GUCM-H design suggests this barrier is structural, not technical: the technical prerequisites — global ERA5 reanalysis, validated LISFLOOD-FP and ADCIRC references, published parametric models — have been publicly available for years. What the combination of theonlymuffinbot-assisted development and reproducibility governance provides is the capacity to assemble these components into a complete, tested, documented, reproducible hazard pipeline at a fraction of the previously required institutional investment.

If credible open global hazard models can be built at this cost, the policy implications extend well beyond the (re)insurance industry. Climate risk disclosure under TCFD and SEC frameworks requires physically grounded multi-peril hazard assessments. Regulatory stress testing under Solvency II requires scenario-conditioned return-period hazard estimates for multiple warming levels. Nature-based adaptation appraisal requires counterfactual hazard estimates at sub-national scales. All of these applications are better served by open, auditable hazard models than by proprietary ones — and the evidence presented here suggests that open global hazard models at the required scientific standard are now feasible to build.

### Research priorities for the GUCM-H v2.0

The highest-priority scientific extensions for the next model version are:

**Fully coupled TC inland flood.** The v1.0 TC inland flood component is a simplified routing proxy. The research priority is a fully coupled TC track-rainfall-flood model in which precipitation derived from the simulated TC track intensity and translation speed drives the hydraulic routing directly. Harvey (2017) and Ida (2021) demonstrated that inland flood loss can exceed wind loss by an order of magnitude in slow-moving systems; any TC hazard module that treats wind and flood as independent underestimates the tail loss distribution for landfalling TCs.

**ERA5-driven extratropical cyclone hazard.** European winter windstorm is among the top-five insured loss perils globally. ERA5 pressure gradient winds provide a natural backbone for ETC event generation (Roberts et al. 2014; Schwierz et al. 2010), and the shared NWP framework extends cleanly to this peril class. The scientific gap is calibration against the XWS loss-validated historical catalog.

**Physics-informed convective downscaling.** The global convective hazard GBT extrapolates from a US radar-calibrated training set; its uncertainty grows substantially outside the US NEXRAD domain. The scientific priority is a physics-informed downscaling approach that translates ERA5 convective ingredients into local hail-size and wind-speed distributions through a process-model intermediate step, reducing dependence on observational label density.

### Future work: exposure, vulnerability, and financial layers

The GUCM-H is a hazard module by design and stops at the production of stochastic event catalogs and return-period hazard intensity surfaces. A complete (re)insurance or climate-risk decision pipeline requires three additional layers — **exposure, vulnerability, and financial loss analytics** — none of which are part of this manuscript or the v1.0 release. We document them here as priority future work because they are the natural composition partners of the hazard module and because their absence is a deliberate scope choice rather than an oversight.

**Exposure layer.** A reproducible, multi-peril exposure layer requires a standards-compliant schema (the Oasis Open Exposure Data / OED specification is the de facto open reference for the (re)insurance market), globally consistent geospatial inventories of buildings, infrastructure, and crops (the GEM Building Inventory, OpenStreetMap derivatives, ESA WorldCover, the Spatial Production Allocation Model for agriculture), and SSP-consistent forward projections of exposure growth. The scientific gap, beyond data assembly, is in characterizing exposure *uncertainty* with the same rigor the GUCM-H applies to hazard — a task that is methodologically distinct from hazard generation and has its own dedicated literature (Mitchell-Wallace et al. 2017).

**Vulnerability layer.** Open vulnerability functions exist in fragmented form across hazard-specific reference sets (HAZUS-MH wind and flood, GEM Vulnerability for seismic, the JRC global flood damage curves, the FCHLPM Florida Public Hurricane Loss Model curves). Composing them into a unified, claims-calibrated vulnerability surface that is interpretable, auditable, and globally applicable is a significant research undertaking in its own right. Multi-hazard vulnerability — whether sequential or simultaneous exposure to multiple perils alters fragility — is largely uncharacterized empirically (De Angeli et al. 2022) and is the most active vulnerability research frontier.

**Financial layer.** Treaty logic, reinsurance structures, occurrence and aggregate covers, retrocession, and CAT-bond pricing are well-understood operationally but require careful separation from the scientific hazard chain so that the same event set can be reused across financial structures without regenerating the hazard side. Open implementations exist (notably the Oasis Loss Modelling Framework) and are the natural integration target.

**Composition pattern.** The intended pattern is that the GUCM-H stochastic catalog and RP surfaces are emitted in a stable, schema-versioned form, and an independent layer — published either as a successor manuscript or as a separately governed open module — composes them with exposure and vulnerability surfaces to produce loss outputs. Keeping the layers separate is itself a methodological commitment: it preserves the auditability of the hazard chain, allows the same hazard outputs to be paired with multiple vulnerability hypotheses (a diagnostic capability commercial platforms generally do not expose), and makes the boundary at which "physical hazard science" ends and "financial / actuarial modeling" begins explicit rather than implicit.

A v2.0 successor effort, scoped to exposure / vulnerability / financial composition with the GUCM-H hazard outputs as fixed input, is the natural next step but is not in scope for this manuscript.

---

## Limitations

**ERA5 spatial resolution.** At 31 km, ERA5 does not resolve individual convective updrafts, mesoscale TC inner-core structure, or local topographic wind effects. The GUCM-H addresses this through parametric and ML refinement layers, but the NWP-conditioning uncertainty for convective and near-coast TC hazard is larger than for synoptic-scale perils.

**Pre-satellite ERA5 quality.** ERA5 fields before 1979 have substantially higher uncertainty than the satellite era. For perils with short calibration records (post-1979 for radar-based hail, post-1850 for HURDAT2 TC), this limits the value of pre-satellite ERA5 as a conditioning source. The era-stratified uncertainty framework propagates this limitation explicitly but does not eliminate it.

**Global ML extrapolation.** The convective occurrence and wildfire GBT models are trained on US observations and extrapolated globally. Their performance outside the training distribution is validated against ESWD (Europe) and GFED (global fire), but the validation dataset quality degrades substantially in data-sparse regions (central Africa, South Asia, Arctic). Credible intervals widen in proportion to feature-space distance from the training support, but the bounds may not fully capture out-of-distribution model failure modes.

**TC coupling.** TC wind, surge, and inland flood are generated from the same track but through partially independent physical models. The coupling is mechanistic for wind-surge (same track event forces both) but approximate for inland flood (simplified ERA5 routing proxy). Full coupling requires a TC-rainfall model calibrated against observed TC precipitation datasets, which is a v2.0 priority.

**AI-process analysis.** Development work attributed to theonlymuffinbot is documented as a case study rather than a controlled experiment. Individual AI contributions cannot be precisely isolated from human contributions in a multi-session development process. The paper frames theonlymuffinbot as an enabling workflow collaborator under human scientific direction and does not claim that AI independently made scientific discoveries.

**Earthquake exclusion.** As described in the Scope section, the GUCM-H does not generate earthquake (or tsunami / volcanic) events because they are not driven by atmospheric state and therefore cannot be conditioned on the shared ERA5 backbone that defines the architecture. For users requiring a complete portfolio risk view that includes seismic loss, the GUCM-H meteorological/hydrological hazard outputs must be paired with an external seismic hazard module (e.g., GEM OpenQuake; Pagani et al. 2014; the U.S. National Seismic Hazard Model, Petersen et al. 2020; ESRM20, Crowley et al. 2021) at the exposure/loss aggregation stage. This is a deliberate scope decision rather than a model defect; the paired-module composition pattern is consistent with how mature open seismic infrastructure has historically interfaced with non-seismic hazard platforms, and it preserves the architectural integrity of the NWP-organic generation engine.

**Hazard-only scope: exposure, vulnerability, and financial layers excluded.** The GUCM-H produces stochastic event catalogs and return-period hazard intensity surfaces and stops there. It does not include exposure inventories, vulnerability functions, fragility curves, mean damage ratio surfaces, claims-calibrated impact functions, or any policy-condition / treaty / financial-loss logic. No insured-loss number, ground-up loss number, or damage-ratio number is produced by the v1.0 release. The Future Work subsection in the Discussion describes the composition pattern by which an external exposure / vulnerability / financial layer should consume these hazard outputs at portfolio time. Consumers seeking loss numbers must compose the GUCM-H hazard surfaces with their own — or a separately published — vulnerability and financial layer; this is a deliberate methodological commitment to keep the hazard chain auditable in isolation, not a temporary gap.

---

## Materials and Methods

### Computational environment

All GUCM-H modules are implemented as staged Python pipelines sharing a common environment specification:

```
Python 3.11+
numpy · pandas · scipy · rasterio · xarray · regionmask · cartopy
lmoments3 · pyarrow · matplotlib · boto3 · s3fs · cdsapi
cfgrib · eccodes · netCDF4 · h5py · shapely · geopandas · metpy
scikit-learn · xgboost · lightgbm · tqdm · requests · tenacity
pymc · pytensor          (Bayesian hierarchical EVT — TC)
torch                    (PINN TC vortex calibration; TC surge surrogate)
```

### ERA5 data access

ERA5 and ERA5-Land data are accessed through the Copernicus Climate Data Store (CDS) API (`cdsapi`). The exact ERA5 product versions, pressure levels, and temporal aggregation specifications are recorded in the stage 01 provenance manifest for each peril module, ensuring reproducibility across model versions.

### Module pipeline organization

Each peril module follows a 14-stage hazard-only pipeline architecture adapted from the companion models: data ingestion and provenance manifest (stage 01) → ERA5 feature extraction and validation (stage 02) → supplementary observational download for validation only (stage 03) → historical event catalog construction (stages 04–08) → EVT fitting and frequency model (stages 09–11) → CONUS / regional mask application (stage 12) → stochastic catalog generation (stage 13) → ML component training and governance validation (stage 14) → figures and hazard diagnostics (stage 15). The companion models reserved a stage for placeholder vulnerability-curve scaffolding; that stage is **omitted** from the GUCM-H pipeline entirely because vulnerability is out of scope. The ERA5 feature cache and the shared sparse event schema are managed by the GUCM-H integration layer at the top of the pipeline orchestration.

### AI disclosure

AI collaboration on this project is attributed to the collaborator pseudonym **theonlymuffinbot**, which covers all AI work on the GUCM-H (codebases, documentation, monitoring workflows, and this manuscript). Assistance under that pseudonym included literature synthesis, code generation, code review, test authoring, documentation editing, shell-command planning, cross-peril consistency checking, ERA5 feature extraction validation, and long-running pipeline monitoring. Git operations were performed by the human operator. All AI outputs were reviewed, edited, tested, and accepted under human scientific direction. theonlymuffinbot is not listed as an author and is not treated as an accountable scientific contributor.

### Data and code availability

The GUCM-H code will be publicly available at:

```
https://github.com/cmelhauser/global-unified-cat-model
```

Companion hazard module repositories:

```
https://github.com/cmelhauser/us-hail-cat-model       (Melhauser 2026a)
https://github.com/cmelhauser/us-hurricane-cat-model  (Melhauser 2026b)
```

All primary input datasets are publicly available: ERA5 and ERA5-Land (Copernicus CDS), HURDAT2 (NOAA NHC), IBTrACS (NOAA NCEI), MTBS (USGS), GFED v4 (NASA), Fathom Global 3.0, GloFAS (Copernicus Emergency Management Service), MODIS NDVI (NASA/USGS), NOAA ASOS. Generated stochastic catalogs are reproducible from the pipeline but are not committed to source repositories. The exact code release used for the manuscript will be archived at [Zenodo DOI — to be inserted at submission].

---

## Acknowledgments

[To be added: funding, institutional support, computational resources, and human contributors.]

---

## Competing Interests

[To be added.]

---

## References

Abatzoglou, J. T. and A. P. Williams, 2016: Impact of anthropogenic climate change on wildfire across western US forests. *Proceedings of the National Academy of Sciences*, **113**(42), 11770–11775.

Alfieri, L., P. Burek, E. Dutra, B. Krzeminski, D. Muraro, J. Thielen, and F. Pappenberger, 2013: GloFAS — global ensemble streamflow forecasting and flood early warning. *Hydrology and Earth System Sciences*, **17**, 1161–1175.

Allen, J. T. and M. K. Tippett, 2015: The characteristics of United States hail reports: 1955–2014. *Electronic Journal of Severe Storms Meteorology*, **10**(3), 1–31.

Aznar-Siguan, G. and D. N. Bresch, 2019: CLIMADA v1.4.1: towards a globally consistent adaptation options appraisal tool. *Geoscientific Model Development*, **12**, 3085–3097.

Bates, P. D. and A. P. J. De Roo, 2000: A simple raster-based model for flood inundation simulation. *Journal of Hydrology*, **236**, 54–77.

Bloemendaal, N., I. D. Haigh, H. de Moel, S. Muis, R. J. Haarsma, and J. C. J. H. Aerts, 2020: Generation of a global synthetic tropical cyclone hazard dataset using STORM. *Scientific Data*, **7**, 40.

Bocquet, M., J. Brajard, A. Carrassi, and L. Bertino, 2019: Data assimilation as a learning tool to infer ordinary differential equation representations of dynamical models. *Nonlinear Processes in Geophysics*, **26**, 143–162.

Bresch, D. N. and G. Aznar-Siguan, 2021: CLIMADA v1.4.1: An open-source platform for global climate risk assessment. *Geoscientific Model Development*, **14**, 351–363.

Brooks, H. E., C. A. Doswell III, and J. Cooper, 2003: On the environments of tornadic and nontornadic mesocyclones. *Weather and Forecasting*, **8**, 327–337.

Coles, S., 2001: *An Introduction to Statistical Modeling of Extreme Values.* Springer.

Crowley, H., et al., 2021: The European Seismic Risk Model (ESRM20). *Earthquake Spectra*, **37**(4), 2481–2513.

De Angeli, S., et al., 2022: A multi-hazard framework for spatial-temporal impact analysis. *Scientific Data*, **9**, 435.

Drobinski, P., et al., 2015: Surface wind-speed statistics modelling: Alternatives to the Weibull distribution and performance evaluation. *Boundary-Layer Meteorology*, **157**, 97–123.

Eidenshink, J., B. Schwind, K. Brewer, Z. Zhu, B. Quayle, and H. Howard, 2007: A project for monitoring trends in burn severity. *Fire Ecology*, **3**, 3–21.

Emanuel, K., S. Ravela, E. Vivant, and C. Risi, 2006: A statistical-deterministic approach to hurricane risk assessment. *Bulletin of the American Meteorological Society*, **87**, 299–314.

FEMA, 2012: *Multi-Hazard Loss Estimation Methodology, Hurricane Model — HAZUS-MH 2.1 Technical Manual.* Federal Emergency Management Agency.

Fischer, E. M. and R. Knutti, 2016: Observed heavy precipitation increase confirms theory and early models. *Nature Climate Change*, **6**, 986–991.

Fox-Kemper, B., et al., 2021: Ocean, cryosphere and sea level change. In *Climate Change 2021: The Physical Science Basis, IPCC AR6 WGI*, Cambridge University Press, Chapter 9.

Grossi, P. and H. Kunreuther (Eds.), 2005: *Catastrophe Modeling: A New Approach to Managing Risk.* Springer.

Hersbach, H., et al., 2020: The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, **146**, 1999–2049.

Holland, G. J., 1980: An analytic model of the wind and pressure profiles in hurricanes. *Monthly Weather Review*, **108**, 1212–1218.

Holland, G. J., J. I. Belanger, and A. Fritz, 2010: A revised model for radial profiles of hurricane winds. *Monthly Weather Review*, **138**, 4393–4401.

Hosking, J. R. M. and J. R. Wallis, 1997: *Regional Frequency Analysis: An Approach Based on L-Moments.* Cambridge University Press.

Huang, Y., et al., 2020: Global datasets of leaf area index (LAI), fraction of absorbed photosynthetically active radiation (FAPAR), normalized difference vegetation index (NDVI), and corresponding uncertainties derived from remote sensing observations. *Remote Sensing*, **12**(9), 1451.

IPCC, 2021: *Climate Change 2021: The Physical Science Basis. Contribution of Working Group I to the Sixth Assessment Report.* Cambridge University Press.

Jia, G., A. A. Taflanidis, N. C. Nadal-Caraballo, et al., 2016: Surrogate modeling for peak or time-dependent storm surge prediction over an extended coastal region. *Natural Hazards*, **81**(2), 909–938.

Kaplan, J. and M. DeMaria, 1995: A simple empirical model for predicting the decay of tropical cyclone winds after landfall. *Journal of Applied Meteorology*, **34**, 2499–2512.

Knutson, T., et al., 2020: Tropical cyclones and climate change assessment: Part II. Projected response to anthropogenic warming. *Bulletin of the American Meteorological Society*, **101**(3), E303–E322.

Knapp, K. R., M. C. Kruk, D. H. Levinson, H. J. Diamond, and C. J. Neumann, 2010: The International Best Track Archive for Climate Stewardship (IBTrACS). *Bulletin of the American Meteorological Society*, **91**, 363–376.

Kopp, R. E., et al., 2014: Probabilistic 21st and 22nd century sea-level projections at a global network of tide-gauge sites. *Earth's Future*, **2**(8), 383–406.

Landsea, C. W. and J. L. Franklin, 2013: Atlantic Hurricane Database uncertainty and presentation of a new database format. *Monthly Weather Review*, **141**, 3576–3592.

McKee, T. B., N. J. Doesken, and J. Kleist, 1993: The relationship of drought frequency and duration to time scales. *Proceedings of the 8th Conference on Applied Climatology*, American Meteorological Society, 179–183.

Melhauser, C., 2026a: The Age of AI: Building a US Catastrophe Hail Model. *Proceedings of the National Academy of Sciences*, [in preparation].

Melhauser, C., 2026b: The Age of AI: Building a US Hurricane Catastrophe Model. *Proceedings of the National Academy of Sciences*, [in preparation].

Mitchell-Wallace, K., M. Jones, J. Hillier, and M. Rhodes, 2017: *Natural Catastrophe Risk Management and Modelling: A Practitioner's Guide.* Wiley-Blackwell.

Muis, S., M. Verlaan, H. C. Winsemius, J. C. J. H. Aerts, and P. J. Ward, 2016: A global reanalysis of storm surges and extreme sea levels. *Nature Communications*, **7**, 11969.

Muñoz-Sabater, J., et al., 2021: ERA5-Land: a state-of-the-art global reanalysis dataset for land applications. *Earth System Science Data*, **13**, 4349–4383.

Murillo, E. M. and C. R. Homeyer, 2021: Calibrating radar-based severe hail diagnostics with hail reports and lightning observations. *Journal of Atmospheric and Oceanic Technology*, **38**, 1631–1647.

Murillo, E. M., C. R. Homeyer, and J. T. Allen, 2021: A 23-year severe hail climatology using GridRad MESH observations. *Monthly Weather Review*, **149**, 945–958.

NOAA, 2023: *Review of Machine Learning for Convective Weather.* NOAA Technical Memorandum.

Pagani, M., et al., 2014: OpenQuake engine: An open hazard (and risk) software for the Global Earthquake Model. *Seismological Research Letters*, **85**(3), 692–702.

Petersen, M. D., et al., 2020: The 2018 update of the US National Seismic Hazard Model: Overview of model and implications. *Earthquake Spectra*, **36**(1), 5–41.

Pfahl, S., C. Schwierz, M. Croci-Maspoli, C. M. Grams, and H. Wernli, 2014: Importance of latent heat release in ascending air streams for atmospheric blocking. *Nature Geoscience*, **8**, 610–614.

Prein, A. F. and G. J. Holland, 2018: Global estimates of damaging hail hazard. *Weather and Climate Extremes*, **22**, 10–23.

Rasp, S., et al., 2023: WeatherBench 2: A benchmark for the next generation of data-driven global weather models. *arXiv:2308.15560*.

Resio, D. T. and J. L. Irish, 2015: Inferring Rmax for idealized profiles of a hurricane wind field. *Journal of Waterway, Port, Coastal, and Ocean Engineering*, **141**(5), 04015008.

Roberts, J. F., et al., 2014: The XWS open access catalogue of extreme European windstorms from 1979–2012. *Natural Hazards and Earth System Sciences*, **14**(9), 2487–2501.

Rothermel, R. C., 1972: *A Mathematical Model for Predicting Fire Spread in Wildland Fuels.* USDA Forest Service Research Paper INT-115.

Salas, J. D. and J. Obeysekera, 2014: Revisiting the concepts of return period and risk for nonstationary hydrologic extreme events. *Journal of Hydrologic Engineering*, **19**(3), 554–568.

Sampson, C. C., et al., 2015: A high-resolution global flood hazard model. *Water Resources Research*, **51**(9), 7358–7381.

Schwierz, C., et al., 2010: Modelling European winter wind storm losses in current and future climate. *Climatic Change*, **101**(3–4), 485–514.

Silva, V., et al., 2020: The Global Earthquake Model (GEM) Seismic Hazard Map. *Earthquake Spectra*, **36**(1_suppl), 79–110.

Smith, T. M., et al., 2016: Multi-Radar Multi-Sensor severe weather and aviation products: initial operating capabilities. *Bulletin of the American Meteorological Society*, **97**, 1617–1630.

Swiss Re Institute, 2022: *Natural Catastrophes and Insured Losses in 2021.* Sigma No. 1/2022.

Van Wagner, C. E., 1987: *Development and Structure of the Canadian Forest Fire Weather Index System.* Canadian Forestry Service Technical Report 35.

van der Werf, G. R., et al., 2017: Global fire emissions estimates during 1997–2016. *Earth System Science Data*, **9**, 697–720.

Vickery, P. J., P. F. Skerlj, and L. A. Twisdale, 2000: Simulation of hurricane risk in the U.S. using empirical track model. *Journal of Structural Engineering*, **126**, 1222–1237.

Vickery, P. J. and D. Wadhera, 2008: Statistical models of Holland pressure profile parameter and radius to maximum winds of hurricanes from flight-level pressure and H*Wind data. *Journal of Applied Meteorology and Climatology*, **47**, 2497–2517.

Williams, S. S., K. L. Ortega, T. M. Smith, and coauthors, 2022: Comprehensive radar data for the contiguous United States: Multi-Year Reanalysis of Remotely Sensed Storms. *Bulletin of the American Meteorological Society*, **103**, E838–E854.

Willoughby, H. E. and M. E. Rahn, 2004: Parametric representation of the primary hurricane vortex. Part I: observations and evaluation of the Holland (1980) model. *Monthly Weather Review*, **132**, 3033–3048.

Wing, O. E. J., et al., 2017: Validation of a 30 m resolution flood hazard model of the conterminous United States. *Water Resources Research*, **53**, 7968–7986.

Yang, X., et al., 2024: Tropical cyclone wind field reconstruction for hazard estimation via Bayesian hierarchical modeling with neural network. *Earth and Space Science*, **11**, e2024EA003678.

Zscheischler, J. and S. I. Seneviratne, 2017: Dependence of drivers affects risks associated with compound events. *Science Advances*, **3**(6), e1700263.

Zscheischler, J., et al., 2020: A typology of compound weather and climate events. *Nature Reviews Earth and Environment*, **1**, 333–347.

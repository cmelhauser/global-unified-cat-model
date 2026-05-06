# Global Unified Catastrophe Model (GUCM)
## Combined Literature Review, Methodology, and Research Review Plan

This document is a **verbatim combination** of:

- `Detailed_Literature_and_Methodology.md`
- `Research_Literature_and_Methodology_Review_Plan.md`

No information has been removed; the two documents are concatenated with a divider for clarity.

---

## Scope Note: GUCM-H is a Hazard-Only Module

The Global Unified Catastrophe Model — Hazard Module (GUCM-H) is **purely a hazard module**. It produces stochastic event catalogs and return-period hazard intensity surfaces and stops there. The following are deliberately **out of scope** for the GUCM-H — they are not deferred backlog items, they are explicit methodological exclusions:

1. **Earthquake (and tsunami / volcanic eruption).** Major drivers of insured and economic catastrophe loss, with mature open scientific infrastructure (GEM OpenQuake, USGS NSHM, ESRM20). Excluded because they are not driven by atmospheric state and cannot share the ERA5 NWP conditioning backbone that defines the GUCM-H architecture. The earthquake / tsunami / volcanic literature review is preserved in full in **Section 3** for completeness.
2. **Exposure modelling.** OED-compatible portfolios, GEM Building Inventory composition, OpenStreetMap-derived inventories, agricultural and infrastructure exposure, SSP-driven exposure-growth projections. Excluded because hazard and exposure are scientifically distinct disciplines; keeping them separate preserves auditability of the hazard chain in isolation. The exposure literature review is preserved in **Section 5** as a future-work reference set.
3. **Vulnerability and fragility curves.** HAZUS-MH wind/flood curves, FCHLPM hurricane curves, GEM Vulnerability, JRC global flood damage curves, multi-hazard fragility, claims-calibrated MDR surfaces. Excluded for the same reason. The vulnerability literature review is preserved in **Section 6** as a future-work reference set.
4. **Financial loss analytics.** Deductibles, limits, attachment points, occurrence/aggregate covers, treaty logic, retrocession, CAT-bond pricing, EP curves. Excluded for the same reason. The financial-loss literature review is preserved in **Section 7** as a future-work reference set.

The pragmatic and scientifically honest position is therefore:

- The earthquake / tsunami / volcanic, exposure, vulnerability, and financial loss literature reviews are **retained in full** in Sections 3, 5, 6, and 7. They are the canonical reference sets for downstream composition or future-work successor projects and ensure the review remains comprehensive across the catastrophe-modelling discipline.
- The **GUCM-H itself does not generate earthquake events, does not maintain exposure inventories, does not include vulnerability functions, and does not produce loss numbers**. Users requiring a complete portfolio risk view should compose GUCM-H hazard outputs with the appropriate external modules at the exposure / loss aggregation stage.
- The PNAS manuscript accompanying this review acknowledges all four scope decisions explicitly (earthquake, exposure, vulnerability, financial) and documents the future-work composition pattern so that the absence of these layers in the GUCM-H is not mistaken for an oversight.

All discussion of these methodologies elsewhere in this document — PSHA, GMPE, exposure schemas, fragility curves, treaty logic — should be read in this scoping context: it is preserved for completeness and future extensibility, not as an indication that the corresponding module exists in v1.0 GUCM-H.

---

# Efficient Hybrid Modeling Architecture for a Global Unified Catastrophe Model: PhD-Quality Literature Review and Methodology

## Introduction
Catastrophe modelling sits at the intersection of atmospheric and geophysical hazard science, geospatial exposure modelling, engineering vulnerability assessment, and financial loss analytics. At its core, the field seeks to represent low-frequency, high-severity events in a way that is physically plausible, statistically coherent, and decision-relevant for insurance, reinsurance, public risk management, and climate adaptation.[1][2]

A scientifically rigorous Global Unified Catastrophe Model (GUCM) must therefore do more than aggregate peril models into a common software package. It must articulate a coherent modelling philosophy for how hazards are generated, how exposure is standardized, how vulnerability is parameterized, how uncertainty is quantified, and how changing climate conditions alter the interpretation of both historical records and stochastic event sets.[2][3][1]

The purpose of this review is to define the most balanced and defensible architecture for such a model. The conclusion reached from the literature is that the strongest methodology is an **Efficient Hybrid Modeling Architecture**: a modular event-based framework in which global dynamical numerical weather prediction (NWP) and reanalysis products provide the large-scale physical backbone; statistical-dynamical and parametric models generate hazard events and first-order footprints; standardized exposure schemas ensure interoperability; interpretable vulnerability functions translate hazard to loss; and machine learning (ML) is used selectively as a constrained surrogate, emulator, or correction layer only where it offers clear gains in efficiency or calibration without undermining physical realism or governance.[4][5][1]

This conclusion is supported by three main strands of evidence. First, open catastrophe platforms such as CLIMADA show that a globally consistent, event-based multi-hazard architecture is feasible and methodologically coherent when hazard, exposure, and vulnerability are treated as separate but linked modules. Second, the weather and climate ML literature shows that hybrid physics-ML approaches are generally more robust than unconstrained end-to-end learned systems in operational or quasi-operational settings, especially under non-stationarity and extrapolation risk. Third, the IPCC AR6 assessment demonstrates that extremes are changing under anthropogenic warming, which means catastrophe models must explicitly accommodate non-stationarity rather than treating the historical record as a sufficient long-run equilibrium sample.[3][6][7][1][2][4]

## Conceptual foundations of catastrophe modelling
The classical catastrophe modelling framework is built on three interacting components: hazard, exposure, and vulnerability. Hazard represents the physical forcing at locations of interest; exposure represents the assets, people, or systems subject to that forcing; and vulnerability represents the damage or loss relationship conditional on intensity. This tripartite structure is also consistent with the IPCC risk framing, in which hazard interacts with exposure and vulnerability to produce adverse impacts.[1][2][3]

This framework remains fundamental because it separates scientific questions that are often conflated in less rigorous implementations. Hazard modelling asks whether the physical event field is realistic in space, time, and intensity. Exposure modelling asks whether the inventory of assets is geospatially and financially coherent. Vulnerability modelling asks whether the mapping from intensity to damage captures structural, occupancy, and contextual variation. Financial modelling then applies contract terms to event loss outputs, but it should remain analytically downstream from the scientific hazard-impact chain.[5][2][1]

The literature also underscores that catastrophe models are not mere forecasting tools. They are synthetic risk engines used to estimate distributions of loss under many possible events, including events not directly observed in the historical record. That is why stochastic event generation, tail calibration, and explicit uncertainty treatment are indispensable rather than optional refinements.[8][1]

## Open and modular catastrophe platforms
CLIMADA is one of the most important references for a GUCM because it operationalizes an open, event-based, globally consistent catastrophe modelling framework. Its architecture separates hazard, exposure, and impact function components and combines them through an engine that computes event-level and annualized impacts across multiple hazards.[9][2][1]

Several methodological lessons follow from CLIMADA. First, a unified catastrophe framework does not require a single hazard-generation paradigm for all perils. Instead, different hazard modules can coexist as long as they expose compatible interfaces to shared exposure and impact components. Second, event-based matrix operations can make multi-hazard impact analysis computationally tractable without sacrificing transparency. Third, uncertainty analysis can be integrated into the platform architecture itself rather than added as an afterthought, as later CLIMADA work on uncertainty and sensitivity analysis makes clear.[10][11][2][1]

Open standards for exposure are equally important. The Oasis Open Exposure Data (OED) specification organizes catastrophe exposure information into validated location, account, and reinsurance structures so that model runs can be repeated and compared across workflows. For a GUCM, OED or an OED-compatible schema is not merely a software convenience; it is a methodological necessity because standardized exposure representation is required for reproducibility, portfolio portability, and credible downstream financial analysis.[12][5]

In practical terms, “OED-compatible” should mean more than column naming. It
should mean:

- the **schema version is pinned** for a given run (and stored in run metadata),
- exposure validation rules are applied consistently, and
- schema changes are treated like API changes (release notes reviewed; migrations
  explicit).

This matters because OED has evolved as an actively maintained standard (e.g.,
recent tooling updates that make specification changes easier to diff and
version-control), so reproducibility requires recording which OED release a run
targets.[44][5]

These open-framework lessons suggest that the GUCM should be architected as a standards-based, modular research platform rather than as a monolithic hazard model. This is particularly important for PhD-level work because it improves falsifiability, benchmarking, and future extensibility across perils, sectors, and climate scenarios.[2][5][1]

## Numerical weather prediction as the physical backbone
Numerical weather prediction remains the most physically grounded method for representing large-scale atmospheric evolution because it solves approximate forms of the governing fluid-dynamical and thermodynamical equations under data-assimilated initial conditions. However, it is computationally expensive, sensitive to unresolved subgrid processes, and not designed as a direct catastrophe loss engine.[6][13][4]

For catastrophe modelling, the proper role of global NWP and reanalysis is therefore foundational but bounded. These systems are best used to provide the large-scale environmental state: steering flow, thermodynamic instability, humidity, background winds, sea-surface conditions, and other fields that condition hazard occurrence and intensity. They are less suitable as the sole operational engine for repeated stochastic portfolio loss generation because running full physics at the required scale is expensive and unnecessary for many risk metrics.[4][6]

The hybrid methodology takes advantage of this distinction. Instead of rerunning the entire atmospheric system, the GUCM ingests NWP or reanalysis-derived state variables as conditioning information for stochastic event generation and hazard refinement. This preserves physical dependence structures while avoiding duplication of the most computationally burdensome part of the workflow.[6][4]

This choice is especially defendable because even state-of-the-art ML weather systems rely heavily on reanalysis datasets created through complex numerical modelling and data assimilation. In other words, learned weather surrogates do not eliminate dependence on physical modelling; they often depend on it at the data-generation stage.[6]

## Machine learning in weather and climate modelling
The 2023 review on machine learning for numerical weather and climate modelling is the most relevant synthesis for this project because it evaluates ML across parameterization, emulation, post-processing, full-model replacement, and hybrid approaches. Its findings are cautious rather than celebratory. ML can produce impressive gains, but robust operational use requires stability in full-model settings, generalization outside the training envelope, and respect for physical constraints such as conservation and closure properties.[4]

This literature is particularly important because it rejects the simplistic assumption that deeper or more complex models are automatically superior. The review notes that strong tabular baselines are often neglected, that architecture comparisons are frequently weak, and that gradient-boosted tree models such as XGBoost can be excellent first choices for many practical tasks because they are efficient, interpretable, and competitive.[4]

Recent hybrid physics-AI studies reinforce this message. Hybrid systems can outperform some numerical baselines in targeted tasks such as short-range extreme precipitation forecasting, but their advantages are task-specific and can deteriorate over longer lead times or broader spatial aggregation. This means a catastrophe model should treat ML as a targeted methodological tool, not as an all-purpose replacement for hazard science.[14][15][4]

The surrogate-modelling literature adds another layer of caution. Reviews of ML surrogates for climate dynamics and data assimilation emphasize that learned components are best framed either as residual corrections or as limited emulators of expensive operators, rather than as unconstrained substitutes for the whole system. This is exactly the setting of catastrophe modelling, where the question is not whether ML can replace everything, but where it can replace enough of the expensive local computation to improve efficiency without sacrificing credibility.[16][17][6][4]

## Hazard-specific methodological implications
### Tropical cyclone
Tropical cyclone modelling is a natural starting point for an Efficient Hybrid Modeling Architecture because the physical and statistical components are already well established in catastrophe science. CLIMADA’s tropical cyclone workflow uses historical tracks, synthetic-event generation, parametric wind modelling, exposure overlays, and impact functions to estimate event losses.[1]

This structure is methodologically strong because it separates track and frequency generation from footprint construction and vulnerability translation. It also reveals the key limitation of many wind-centric tropical cyclone models: damaging losses often arise from compound hazard processes involving wind, rainfall, surge, and local antecedent conditions rather than wind alone.[3][1]

A PhD-quality GUCM should therefore model tropical cyclone as a coupled multi-component hazard. The recommended approach is to generate stochastic or perturbed tracks from historically grounded catalogs, condition intensity evolution on environmental state variables from reanalysis or NWP, compute the first-order wind field with a parametric model, and then estimate local rainfall or surge refinements using surrogate methods trained on benchmark hydrodynamic or high-resolution physical outputs.[18][14][1]

This is more defensible than either a wind-only catastrophe model or an unconstrained deep-learning cyclone model. It preserves physical interpretability in track and wind structure while allowing efficient refinement where the most severe computational bottlenecks occur.[18][1]

### Flood and precipitation-linked hazards
Flood risk is notoriously difficult to model because it depends on atmospheric forcing, hydrologic routing, terrain, infrastructure, land cover, and local drainage processes. Full 1D/2D hydrodynamic simulations are scientifically rich but computationally expensive, particularly when many stochastic events and exposure locations must be evaluated.[19]

The literature therefore supports a layered methodology. Broad flood hazard envelopes should be defined using physically informed rainfall and runoff proxies, basin logic, or benchmark hydrologic/hydraulic models. Local inundation depths or local severity refinements can then be estimated with surrogate or emulator models trained on a curated set of high-fidelity reference runs.[19][18][6]

This design is balanced because it preserves the physically meaningful structure of flood generation while acknowledging that running expensive hydraulics for every event is often unnecessary and impractical. It also supports uncertainty quantification more naturally than a purely black-box approach because surrogate error can be measured against explicit physical references.[16][19]

### Severe convective storm and hail
Severe convective hazards are difficult because the most damaging processes occur below the native resolution of many global models, and observational labels for hail, tornado, or severe straight-line wind are often sparse or inconsistent. The NOAA review of machine learning for convective weather indicates that ML can be useful in severe-weather prediction, but it also highlights the importance of data quality, event rarity, and evaluation rigor.[20]

A defendable catastrophe methodology should therefore use ingredient-based hazard proxies derived from physical model output, such as CAPE, shear, moisture, and freezing-level metrics, and then apply statistical or ML calibration to translate these ingredients into regional hazard occurrence or severity probabilities.[20][4]

This approach avoids overstating local certainty while still leveraging available physical and statistical information. It is more credible than attempting to infer fully synthetic building-scale convective loss footprints directly from coarse atmospheric fields.[20]

### Storm surge
Storm surge is one of the clearest examples where surrogate modelling is scientifically and computationally justified. The literature on rapid surge prediction from tropical cyclone track time series shows that ML surrogates can reproduce useful peak-surge behaviour at much lower cost than full hydrodynamic models in relevant settings.[18]

For a GUCM, this implies a two-stage methodology. A benchmark hydrodynamic model or curated external hydrodynamic dataset should define training and validation truth. A constrained surrogate, using track and environment features, can then be used in operational event generation to estimate local surge response or peak surge metrics.[16][18]

This is precisely the kind of targeted substitution that the broader hybrid-modelling literature recommends: replace only the computationally expensive local operator, not the entire physical hazard narrative.[16][4]

### Wildfire and compound extremes
The IPCC AR6 review highlights stronger evidence for changes in compound extremes, drought-related processes, and fire weather under warming. This has important implications for unified catastrophe modelling because wildfire and other compound hazards depend heavily on antecedent states, weather sequences, and interacting drivers rather than a single instantaneous forcing.[3]

A balanced methodology should therefore represent wildfire and similar hazards through staged submodels: environmental conditioning from weather and climate state variables, ignition or trigger probability, spread-potential proxies, and vulnerability overlays. ML may be useful in ignition or spread-potential classification, but only when trained on physically meaningful variables and validated across regions and climate states.[3][4]

## Climate change, non-stationarity, and scenario conditioning
The IPCC AR6 Working Group I assessment is decisive on one methodological point: the climate of extremes is changing, and many forms of weather and climate extremes show stronger evidence of human influence than was available in earlier assessments. Heavy precipitation, drought in some regions, fire weather, compound extremes, and aspects of tropical cyclone rainfall and intensity are all implicated in this updated evidence base.[7][3]

For catastrophe modelling, this means that stationarity can no longer be treated as a default assumption. Historical catalogs remain essential because they ground model calibration in observed processes and losses. But those catalogs must be interpreted as conditional samples from a changing climate state rather than as time-invariant frequency generators.[7][3]

A PhD-quality methodology should therefore include explicit climate conditioning. At minimum, it should support scenario-based perturbation of event frequency, intensity, or environmental conditioning variables under alternative global warming levels. Ideally, it should distinguish among present-climate calibration, near-term conditioning, and long-horizon scenario analysis rather than collapsing all outputs into a single “annual loss” number.[21][3]

This distinction matters because validation against the recent past does not by itself establish adequacy for future risk assessment. A model may fit current-period losses and still fail to represent future intensification or shifts in hazard geography.[3]

## Proposed methodology
### Modelling philosophy
The proposed GUCM methodology is a **hybrid statistical-dynamical hazard framework** organized into four layers: climate and weather conditioning, event generation, hazard footprint construction, and selective ML refinement.[1][4]

> **Scope reduction note.** Earlier drafts of this methodology proposed a six-layer design that included Layer 5 (exposure and vulnerability modelling) and Layer 6 (financial loss analytics). The GUCM-H scope has since been **reduced to a pure hazard module**: Layers 5 and 6 are explicitly removed from the methodology and from the implementation plan, and the corresponding peril-by-peril literature (Sections 5, 6, and 7 of this document) is preserved only as a future-work reference set. The composition of GUCM-H hazard outputs with exposure / vulnerability / financial layers is documented as future work in the PNAS manuscript Discussion (`docs/pnas_unified_multipleril_article.md`) and is the responsibility of a separately governed downstream module or a v2.0 successor effort.

This layered design is superior to a monolithic model because it permits each scientific function to be validated with appropriate evidence. Physical realism is concentrated where it matters most for large-scale dependence and causal structure. Parsimonious statistical and parametric models are used where they are already well established in catastrophe science. ML is constrained to narrower tasks where it can be benchmarked directly against higher-fidelity or better-understood references.[6][1][4]

### Layer 1: Climate and weather conditioning
The first layer ingests global NWP or reanalysis data to define the environmental backbone of hazard occurrence and evolution. Variables may include steering winds, sea-surface state, column moisture, instability, large-scale pressure patterns, soil moisture proxies, drought indicators, and other fields relevant to the peril under study.[4][3]

This layer is not itself the catastrophe model. Its role is to provide physically coherent conditioning information so that downstream stochastic and parametric components preserve meaningful dependence structures.[6][4]

### Layer 2: Event generation
The second layer builds stochastic event catalogs using statistical-dynamical generators that are anchored to historical observations but expanded through physically constrained perturbations. For tropical cyclone this may involve track perturbation, frequency weighting, and environmental conditioning. For other perils it may involve event resampling, copula-like dependence structures, or peril-specific stochastic generators informed by climate state variables.[8][1]

This layer must produce event sets rich enough to support tail estimation and portfolio stress testing. Pure historical replay is insufficient because the empirical sample is too short for many return-period questions, while unconstrained learned generation is insufficiently transparent for defensible tail modelling.[1][4]

### Layer 3: Primary hazard footprint construction
The third layer computes the first-order hazard footprint using the simplest physically credible model available for the relevant peril. Parametric wind models remain appropriate for cyclone wind. Reduced-form hydrologic or surge proxies may define broad flood or coastal hazard envelopes. Earthquake is a major driver of insured and economic catastrophe loss but is **not part of the GUCM-H** because it is not a meteorological peril and therefore cannot be generated from the shared ERA5 NWP conditioning backbone; if required for a complete portfolio view, earthquake hazard should be supplied by an external seismic module (e.g., GEM OpenQuake, USGS NSHM) and combined at the exposure/loss aggregation stage rather than inside this hazard generation engine.[8][1]

The key methodological principle is proportionality: the modelling complexity should match the decision variable. If a portfolio analysis requires event-level loss ranking rather than street-by-street dynamic flow simulation, then a transparent reduced-form or parametric method may be preferable to an expensive full solver.[19][1]

### Layer 4: Selective ML refinement
The fourth layer applies ML only where there is a strong justification in terms of efficiency, calibration, or local refinement. The preferred model classes are, in order, generalized additive models, linear models with interactions, gradient-boosted trees, random forests, small feed-forward neural networks, and only then compact convolutional architectures for localized gridded tasks.[4]

The most appropriate tasks for this layer are residual bias correction in hazard footprints, local downscaling of hazard intensities, and surrogate emulation of computationally expensive local hazard operators (e.g. ADCIRC storm surge, LISFLOOD-FP hydraulic flood). These uses are consistent with the broader climate-ML literature, which shows that constrained correction and surrogate tasks are more stable and auditable than unconstrained full replacement.[17][18][16][6][4]

A critical requirement is that every ML component must have a reference baseline and an out-of-sample validation design. Complex models should only be retained if they materially outperform simpler alternatives on metrics relevant to catastrophe modelling rather than generic forecast error alone.[4]

### Future work — composition with exposure, vulnerability, and financial layers (out of scope for GUCM-H v1.0)

The hazard chain ends at Layer 4. Earlier drafts of this methodology contemplated additional layers for exposure modelling, vulnerability functions, and financial loss analytics; those layers are **not** part of the GUCM-H. This subsection documents the composition pattern that downstream consumers should follow if they need a full loss pipeline; it is intentionally short because the layers are out of scope here.

- **Exposure (out of scope).** A complete (re)insurance pipeline requires an OED-compatible exposure schema (Oasis Open Exposure Data) populated with global, multi-peril building, infrastructure, and crop inventories (e.g. GEM Building Inventory; OpenStreetMap-derived inventories; ESA WorldCover; SPAM for agriculture). SSP-consistent exposure-growth projections layer on top. The scientific gap, beyond data assembly, is uncertainty characterisation in exposure.[5][12]
- **Vulnerability (out of scope).** Open vulnerability functions exist in fragmented form (HAZUS-MH, GEM Vulnerability, JRC global flood damage curves, FCHLPM hurricane curves). Composing them into a unified, claims-calibrated, interpretable surface — and characterising multi-hazard fragility (sequential or simultaneous exposure to multiple perils) — is a research undertaking in its own right.[2][1]
- **Financial (out of scope).** Treaty logic, deductibles, limits, attachment points, occurrence/aggregate covers, retrocession, and CAT-bond pricing are well-understood operationally and have an open implementation target in the Oasis Loss Modelling Framework.[5][1]

The intended composition pattern: GUCM-H stochastic event catalogs and RP intensity surfaces are emitted in a stable, schema-versioned form; an externally governed exposure + vulnerability + financial layer (a v2.0 successor effort or a third-party module) consumes them at portfolio time. Keeping the hazard chain auditable in isolation — and refusing to bury vulnerability assumptions inside the hazard module — is itself a methodological commitment, not a logistical convenience.

Sections 5, 6, and 7 of this document (Exposure Module, Vulnerability and Fragility Module, Financial and Loss Modelling) are preserved as a future-work reading list. None of the methods reviewed there are implemented inside the GUCM-H pipeline.

## Uncertainty quantification and validation
A PhD-quality catastrophe methodology must treat uncertainty as a central object of analysis, not as a reporting appendix. CLIMADA’s uncertainty and sensitivity work shows that uncertainty can be propagated through hazard, exposure, and vulnerability inputs and that the relative importance of these sources may vary substantially across contexts.[11][2]

The proposed methodology should distinguish at least five uncertainty classes: aleatory event variability, hazard-model structural uncertainty, exposure uncertainty, vulnerability uncertainty, and surrogate-model uncertainty. Where climate conditioning is included, scenario uncertainty and climate-response uncertainty should also be separated conceptually from present-climate calibration error.[2][16][3]

Operationally, this implies building uncertainty analysis into the workflow
itself (not just producing a post-hoc “±X%” range). In CLIMADA, the UNSEQUA
module is an example of this approach: it supports global uncertainty and
sensitivity analysis (e.g., quasi-Monte Carlo sampling and sensitivity indices
via established tooling) in a way that encourages repeatable, comparable runs.[45][2]

Validation should be multi-layered:

- hindcast reconstruction of major events against observed hazard and loss patterns,[3][1]
- distributional validation of stochastic event catalogs,[1]
- exceedance-curve comparisons where benchmark or market data exist,[8][1]
- cross-regional transfer tests for vulnerability and surrogate models,[16][4]
- and sensitivity analysis to determine which inputs dominate output variance.[11][2]

For ML components, additional controls are required. These include benchmarking against simple baselines, testing on out-of-time and out-of-region samples, checking calibration and residual structure, and documenting conditions under which the model must revert to a physical or statistical baseline.[6][4]

## Surrogate model governance
Because hybrid architectures depend partly on ML substitution, a dedicated governance protocol is required. The literature on ML for NWP and climate dynamics repeatedly warns that unconstrained models can fail by violating conservation principles, drifting outside their training envelope, or appearing skillful under narrow metrics while degrading in realistic operational settings.[6][4]

Accordingly, the GUCM should establish formal substitution criteria. A surrogate model should only replace a physical or empirical module if: the reference truth dataset is well defined; the benchmark error tolerance is established in advance; the surrogate shows stable performance under cross-validation and edge-case testing; and its failure modes are documented.[16][4]

The governance framework should also define fallback logic. If the surrogate is queried under conditions far from its training support, or if confidence diagnostics deteriorate, the model should revert to the baseline physical or empirical method rather than silently extrapolating.[16][4]

More broadly, a GUCM intended for (re)insurance decision support should treat
catastrophe modelling as “model risk management”, not just modelling. A useful
reference point is the general model governance framing in SR 11-7 (development
and use controls, independent validation, and oversight/governance). While SR
11-7 is banking guidance, the core pillars map cleanly to catastrophe models:
conceptual soundness, outcomes analysis/backtesting, ongoing monitoring, and
clear ownership and change control.[46]

For climate-related use, governance should also anticipate supervisory
expectations around scenario use in ORSA/stress testing and the interpretability
of scenario-conditioned outputs (acute physical risk vs chronic; time horizon;
assumptions about adaptation and exposure evolution).[47]

## Data governance and interoperability
A mature catastrophe platform must also be a data-governed platform. This means versioned hazard inputs, documented transformations, source provenance, reproducible stochastic catalogs, standardized exposure schemas, and explicit separation between calibration datasets and production datasets.[5][1]

This is more than good software engineering. It is a scientific requirement because catastrophe models are composite systems built from heterogeneous data sources with different spatial, temporal, and epistemic properties. Without careful governance, it becomes impossible to attribute output changes to hazard science, vulnerability updates, portfolio edits, or implementation error.[5][1]

At minimum, the GUCM should include metadata for hazard source, event-generation version, vulnerability-function version, exposure-validation status, and climate-conditioning scenario. This creates an audit trail that is essential for both research reproducibility and operational trust.[5][1]

## Why an Efficient Hybrid Modeling Architecture is the most defensible choice
The literature does not support a purely historical, purely full-physics, or purely AI-first catastrophe architecture as the best general solution. A purely historical model is limited by sample length and is increasingly strained by non-stationarity. A purely full-physics chain is often too computationally expensive and too operationally inflexible for repeated stochastic loss analysis across multiple portfolios and scenarios. A purely AI-driven model is difficult to govern, difficult to explain, and vulnerable to extrapolation failure under changing hazard distributions.[19][3][4][6]

The hybrid architecture is superior because it allocates each modelling family to the task it handles best. NWP and reanalysis provide physical backbone and coherent environmental dependence. Statistical-dynamical generators provide tractable tail expansion. Parametric or reduced-form physical models provide interpretable first-order footprints. ML provides targeted efficiency gains and corrections where the mapping is narrow enough to validate. Standardized exposure schemas and interpretable vulnerability functions preserve portability and governance.[5][4][1]

This is the most balanced choice scientifically because it respects physical process knowledge, observational limitation, and climate non-stationarity simultaneously. It is also the most balanced choice computationally because it avoids unnecessary high-fidelity computation without collapsing into opaque approximation.[4][6][16]

## Recommended final methodology

The most balanced and PhD-defensible **hazard-only** methodology for the GUCM-H is therefore the following. Items 1–8 are in scope for v1.0; items 9–11 describe how this hazard module composes with the out-of-scope downstream layers.

**In scope (GUCM-H v1.0 — pure hazard module):**

1. Adopt a modular four-layer hazard architecture (climate conditioning → event generation → parametric footprints → governed ML refinement) with stable, schema-versioned outputs that downstream layers can consume.[2][1]
2. Use global NWP and reanalysis as the environmental conditioning backbone for weather-sensitive perils.[6][4]
3. Build stochastic event catalogs with statistical-dynamical generators anchored to historical observations but expanded through physically constrained perturbation.[1]
4. Compute primary hazard footprints with the simplest physically credible parametric or reduced-form models suited to the decision variable.[19][1]
5. Apply ML only for constrained residual correction, local downscaling, or surrogate emulation of computationally expensive local operators, after strong baseline comparison.[18][16][4]
6. Quantify uncertainty across hazard-model structural, observational-record, frequency-parameter, severity-parameter, and stochastic Monte Carlo categories.[11][2][3]
7. Explicitly incorporate non-stationarity and climate conditioning into the interpretation and perturbation of event sets.[7][3]
8. Institute formal ML / surrogate-model governance — documented baseline, OOS validation, pre-specified tolerance, out-of-support detector, fallback rule — and maintain full data provenance, versioning, and reproducible model lineage.[16][4][5][1]

**Out of scope for GUCM-H v1.0 (future work for a downstream successor module):**

9. *(Future work — exposure.)* Represent exposure data in OED-compatible structures to ensure interoperability and repeatability when composed with the GUCM-H hazard outputs at portfolio time.[5]
10. *(Future work — vulnerability.)* Use interpretable vulnerability functions as the loss translation layer, with claims-based residual calibration where data support it; characterise multi-hazard fragility.[2][1]
11. *(Future work — financial.)* Apply deductibles, limits, attachment points, and treaty logic to ground-up loss outside the hazard chain so the hazard module's event set remains reusable across multiple financial structures without regenerating the science.[5][1]

This methodology offers the strongest available compromise between realism, transparency, tractability, and adaptability. It is grounded in the core catastrophe-modelling literature, aligned with current evidence on changing extremes, and consistent with the best-supported role of ML in weather and climate systems as of 2026.[3][4][1]

## References

- **[1]** *A Global Weather and Climate Risk Assessment Platform*. `https://gmd.copernicus.org/articles/12/3085/2019/`
- **[2]** *Uncertainty and sensitivity analysis for probabilistic weather and climate-risk modelling: an implementation in CLIMADA v3.1.0*. `https://gmd.copernicus.org/articles/15/7177/2022/`
- **[3]** *IPCC AR6 WGI Chapter 11: Weather and Climate Extreme Events in a Changing Climate*. `https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-11/`
- **[4]** *Machine learning for numerical weather and climate modelling*. `https://gmd.copernicus.org/articles/16/6433/2023/`
- **[5]** *Oasis Open Exposure Data (OED) specification*. `https://oasislmf.github.io/sections/OED.html`
- **[6]** *Surrogate modeling for the climate sciences: dynamics with machine learning and data assimilation* (Frontiers). `https://www.frontiersin.org/journals/applied-mathematics-and-statistics/articles/10.3389/fams.2023.1133226/full`
- **[7]** *IPCC AR6 WGI Chapter 11 (PDF)*. `https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter11.pdf`
- **[8]** *Exploring the impact of spatial correlations of earthquake ground motions in the catastrophe modelling process: a case study for Italy*. `https://link.springer.com/10.1007/s10518-022-01413-z`
- **[9]** *CLIMADA overview (user guide)*. `https://climada-python.readthedocs.io/en/v6.1.0/user-guide/1_main_climada.html`
- **[10]** *A Global Weather and Climate Risk Assessment Platform* (PDF mirror). `https://eca-network.org/wp-content/uploads/2026/03/A-Global-Weather-and-Climate-Risk-Assessment-Platform.pdf`
- **[11]** *Uncertainty and sensitivity analysis for natural risk and adaptation appraisal modeling with CLIMADA* (EGU21 abstract). `https://meetingorganizer.copernicus.org/EGU21/EGU21-1773.html`
- **[12]** *Oasis Platform for Catastrophe and Climate Change Risk Assessment and Adaptation*. `https://www.climatefinancelab.org/ideas/oasis-platform-for-catastrophe-and-climate-change-risk-assessment-and-adaptation/`
- **[13]** *Machine Learning: complement or replacement of Numerical Weather Prediction?* `https://socialmetwork.blog/2021/10/15/machine-learning-complement-or-replacement-of-numerical-weather-prediction/`
- **[14]** *Hybrid physics–AI outperforms numerical weather prediction for extreme precipitation forecasting* (Nature). `https://www.nature.com/articles/s41612-024-00834-8`
- **[15]** *Hybrid physics–AI outperforms numerical weather prediction…* (PubMed record). `https://pubmed.ncbi.nlm.nih.gov/39569040/`
- **[16]** *Surrogate modeling for the climate sciences…* (PDF). `https://www.frontiersin.org/articles/10.3389/fams.2023.1133226/pdf`
- **[17]** *Using machine learning to correct model error in data assimilation and forecast applications* (arXiv). `http://arxiv.org/pdf/2010.12605.pdf`
- **[18]** *Rapid prediction of peak storm surge from tropical cyclone…* (Virginia Tech). `https://vtechworks.lib.vt.edu/bitstream/10919/108051/2/VASG_C1PKNet__1st_revision_black_pdfa.pdf`
- **[19]** *A novel integrated urban flood risk assessment approach…* `https://linkinghub.elsevier.com/retrieve/pii/S0301479724018966`
- **[20]** *Review of Machine Learning for Convective Weather* (NOAA). `https://repository.library.noaa.gov/view/noaa/54050/noaa_54050_DS1.pdf`
- **[21]** *IPCC AR6 WGI First-Order Draft Chapter 11 (PDF)*. `https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_FOD_Chapter11.pdf`
- **[22]** *Climate Impact Modelling Framework* (arXiv). `https://arxiv.org/pdf/2209.12080.pdf`
- **[23]** *Uncertainty and sensitivity analysis for probabilistic weather and climate-risk modelling…* (GMD PDF). `https://gmd.copernicus.org/articles/15/7177/2022/gmd-15-7177-2022.pdf`
- **[24]** *CLIMADA v1.4.1: Towards a globally consistent adaptation options appraisal tool* (GMD). `https://gmd.copernicus.org/articles/14/351/2021/gmd-14-351-2021.pdf`
- **[25]** *A Cloud-Enabled Application Framework for Simulating Regional-Scale Impacts of Natural Hazards on the Built Environment* (Frontiers). `https://www.frontiersin.org/articles/10.3389/fbuil.2020.558706/pdf`
- **[26]** *Global multi-hazard risk assessment in a changing climate* (PMC). `https://pmc.ncbi.nlm.nih.gov/articles/PMC11636830/`
- **[27]** *Regional Climate Model Evaluation System powered by Apache Open Climate Workbench v1.3.0…* (GMD). `https://gmd.copernicus.org/articles/11/4435/2018/gmd-11-4435-2018.pdf`
- **[28]** *Improving the Findability of Digital Objects in Climate Science by Adopting the FDO Concept* (Zenodo). `https://zenodo.org/records/10960301/files/Lightning_Talk.pdf`
- **[29]** *Integrating climate model projections into environmental risk assessment: A probabilistic modeling approach* (IEAM). `https://academic.oup.com/ieam/article/20/2/367/7725138`
- **[30]** *An implementation in CLIMADA v3.1.0* (preprint). `https://gmd.copernicus.org/preprints/gmd-2021-437/gmd-2021-437.pdf`
- **[31]** *CLIMADA – Climate Risk & Adaptation Platform (ETH Zurich)*. `https://climada.ethz.ch`
- **[32]** *CLIMADA Python (GitHub)*. `https://github.com/CLIMADA-project/climada_python`
- **[33]** *CLIMADA Project (IADB knowledge portal)*. `https://knowledge.iadb.org/en/open-knowledge/code-development/open-source-solution/climada-project`
- **[34]** *Catastrophe Model Evaluation: Best Practice*. `https://content.actuaries.asn.au/resources/resource-ce6yyqn64sx3-786882053-16075`
- **[35]** *Climate Surrogates for Scalable Multi-Agent Reinforcement…* (arXiv HTML). `https://arxiv.org/html/2510.07971v1`
- **[36]** *Open Data Transformation Framework (ODTF) user guide*. `https://oasislmf.github.io/OpenDataTransform/`
- **[37]** *Uncertainty in Catastrophe Modelling* (Actuaries Institute). `https://actuaries.org/app/uploads/2025/08/powerdot-ASTIN2014-krvavych.pdf`
- **[38]** *Using surrogate modeling to predict storm surge…* (Nature). `https://www.nature.com/articles/s44304-024-00032-9`
- **[39]** *CLIMADA | Tools (Climate-ADAPT)*. `https://climate-adapt.eea.europa.eu/en/metadata/tools/climada`
- **[40]** *Sources, Nature, and Impact of Uncertainties on…* (NICEE). `https://www.iitk.ac.in/nicee/wcee/article/13_1635.pdf`
- **[41]** *Creating ML Surrogate for Computationally Expensive…* (Stanford ICME). `https://icme.stanford.edu/sites/g/files/sbiybj17116/files/media/file/icme_louyang_fmeng_1.pdf`
- **[42]** *Open Data Transformation Framework (ODTF) and the Catastrophe Resiliency Council (CRC)*. `https://oasislmf.org/application/files/6716/8475/1367/6._Ben_Hayes_and_Mark_Cravens_Open_Data_Transformation_Framework_ODTF_and_the_Catastrophe_Resiliency_Council_CRC.pdf`
- **[43]** *Understanding Cat Model Uncertainty* (Fathom). `https://www.fathom.global/insight/understanding-cat-model-uncertainty/`
- **[44]** *Oasis Open Data Standards (OED) releases and change history*. `https://github.com/OasisLMF/OpenDataStandards/releases`
- **[45]** *UNSEQUA uncertainty & sensitivity analysis (CLIMADA docs)*. `https://climada-python.readthedocs.io/en/latest/user-guide/unsequa.html`
- **[46]** *Supervisory Letter SR 11-7: Guidance on Model Risk Management* (Federal Reserve). `https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm`
- **[47]** *EIOPA application guidance on climate change materiality assessments and climate change scenarios in ORSA*. `https://www.eiopa.europa.eu/publications/application-guidance-climate-change-materiality-assessments-and-climate-change-scenarios-orsa_sl`

---

# Global Unified Catastrophe Model
## Exhaustive Research Literature and Methodology Review Plan
### Context: (Re)Insurance — Comprehensive & Exhaustive Depth

---

> **Purpose.** This document provides a structured, authoritative plan for conducting an exhaustive literature and methodology review in support of developing a Global Unified Catastrophe (Cat) Model for (re)insurance applications. It covers every major sub-discipline — from multi-peril hazard science through exposure modelling, vulnerability functions, financial loss modelling, inter-peril correlation, uncertainty quantification, climate change integration, and machine learning methods — and concludes with identified research gaps and a prioritised annotated reading list.

---

## Table of Contents

1. [Conceptual Framework of a Unified Cat Model](#1-conceptual-framework)
2. [Hazard Module — Meteorological Perils](#2-meteorological-perils)
3. [Hazard Module — Geophysical Perils](#3-geophysical-perils)
4. [Hazard Module — Climate-Driven and Emerging Perils](#4-climate-driven-perils)
5. [Exposure Module](#5-exposure-module)
6. [Vulnerability and Fragility Module](#6-vulnerability-and-fragility-module)
7. [Financial and Loss Modelling](#7-financial-and-loss-modelling)
8. [Correlation, Dependence, and Portfolio Aggregation](#8-correlation-dependence-aggregation)
9. [Uncertainty Quantification and Model Validation](#9-uncertainty-quantification-and-validation)
10. [Climate Change Integration](#10-climate-change-integration)
11. [Computational and AI/ML Methods](#11-computational-and-aiml-methods)
12. [Data Sources, Standards, and Open Frameworks](#12-data-sources-standards-open-frameworks)
13. [Research Gaps and Frontier Questions](#13-research-gaps-and-frontier-questions)
14. [Annotated Priority Reading List](#14-annotated-priority-reading-list)

---

## 1. Conceptual Framework

### 1.1 What is a Unified Cat Model?

A Global Unified Catastrophe Model (GUCM) is a probabilistic, multi-peril, multi-region framework that estimates the probability distribution of insured losses arising from natural and man-made catastrophic events across a global portfolio. Unlike peril-specific vendor models (RMS, AIR, Verisk/AIR for specific geographies and perils), a GUCM:

- Integrates **hazard modules** across all relevant perils in a physically consistent framework.
- Maintains a **common exposure schema** (e.g., Open Exposure Data / OED standard).
- Applies a **unified vulnerability library** with consistent resolution and uncertainty treatment.
- Produces **correlated event losses** across perils, regions, and business lines, enabling portfolio-level EP curves, TVaR, and reinsurance optimisation.
- Supports **forward-looking climate scenarios** (IPCC SSP1-1.9 through SSP5-8.5) embedded within hazard frequency and severity distributions.

### 1.2 Architectural Components

Every rigorous cat model — unified or peril-specific — is decomposed into four canonical modules:

| Module | Description | Key Outputs |
|---|---|---|
| **Hazard** | Simulates the physical intensity of events (wind speed, ground motion, flood depth, etc.) at exposure locations. | Stochastic event set; intensity footprints; hazard maps |
| **Exposure** | Defines insured assets (location, construction, occupancy, value). | Geocoded, attributed exposure database |
| **Vulnerability** | Maps hazard intensity to damage ratios for each asset class. | Mean damage ratio (MDR); damage ratio distributions |
| **Financial** | Translates damage ratios × replacement values into ground-up losses and applies policy conditions, reinsurance structures. | Ground-up loss (GUL); gross loss; net loss; EP curves |

A GUCM adds a fifth architectural concern: **correlation and aggregation**, which links event losses across perils and regions in a statistically rigorous way.

### 1.3 Why Unified? The (Re)Insurance Case

From a (re)insurance perspective, the strategic value of a unified model lies in:

- **Portfolio aggregation accuracy.** A single probabilistic event set spanning all perils allows consistent computation of aggregate EP curves without double-counting or gap-filling assumptions between peril-specific models.
- **Treaty and retrocession pricing.** Multi-peril reinsurance structures (e.g., aggregate XL covers) require correlated loss distributions across perils.
- **Capital efficiency.** Solvency II SCR, Lloyd's Realistic Disaster Scenarios (RDS), and rating agency capital models require consistent tail risk quantification across peril classes.
- **Emerging peril integration.** Wildfire, flood, and climate-adjusted wind are increasingly material; a unified platform reduces integration friction.
- **Regulatory alignment.** EIOPA guidelines on climate stress testing and the PRA's CBES exercise require scenarios that span multiple perils and time horizons.

### 1.4 Vendor Model Landscape

Understanding the existing commercial model ecosystem is prerequisite to designing a GUCM. Key references:

- **Verisk (AIR Worldwide):** Touchstone platform; models for ~90 countries across TC, EQ, flood, wildfire, hail, winter storm. Recognised for their probabilistic event sets and secondary uncertainty frameworks. See: *Mitchell-Wallace et al. (2017), Natural Catastrophe Risk Management and Modelling*.
- **Moody's RMS:** Risk Link / RMS One platform; strong in EQ (UCERF integration), TC, European windstorm, flood. Notable for their Climate Change models and their probabilistic PDHL (Primary Demand, Hazard, Loss) workflow.
- **Karen Clark & Company (KCC):** Open model architecture; transparent event sets. Published comparative studies with AIR/RMS.
- **Oasis LMF (open source):** Open Loss Modelling Framework — open-source platform for building and running vendor-neutral cat models. Underpins JBA Flood, UCL EQ, and other open models.
- **JBA Risk Management:** Global flood; detailed high-resolution hydraulic model outputs.
- **Swiss Re CatNet / Munich Re NatCatSERVICE:** Proprietary internal models driving cedant advisory and retrocession pricing.

### 1.5 Key Literature for the Conceptual Framework

- Mitchell-Wallace, K., Jones, M., Hillier, J., & Rhodes, M. (2017). *Natural Catastrophe Risk Management and Modelling: A Practitioner's Guide*. Wiley-Blackwell. [**Foundational practitioner reference**]
- Grossi, P., & Kunreuther, H. (Eds.) (2005). *Catastrophe Modeling: A New Approach to Managing Risk*. Springer.
- Woo, G. (2011). *Calculating Catastrophe*. Imperial College Press.
- Khare, S., et al. (2015). "A framework for a global, multi-hazard catastrophe model." *Natural Hazards and Earth System Sciences*, 15, 2543–2555. [**First published attempt at GUCM framework**]
- Zscheischler, J., et al. (2020). "A typology of compound weather and climate events." *Nature Reviews Earth & Environment*, 1, 333–347.
- OASIS LMF documentation: https://oasislmf.org

---

## 2. Meteorological Perils

### 2.1 Tropical Cyclones (TC)

#### 2.1.1 Hazard Science

Tropical cyclone hazard modelling integrates track simulation, wind field modelling, and precipitation/surge coupling. The field has three main methodological traditions:

**Historical track resampling / bootstrapping.** Generates synthetic tracks by perturbing historical IBTrACS observations. Computationally inexpensive but limited by the ~170-year observational record.

**Physically-based stochastic track models.** The dominant commercial approach. Key examples:
- *Emanuel et al. (2006)* — seeding-and-track model using large-scale atmospheric reanalysis; generates ~106 synthetic TC events per basin.
- *Vickery et al. (2000)* — HURDAT-based regression approach widely used in US Gulf/Atlantic models.
- Darling (1991); James & Mason (2005) — early parametric approaches.

**Dynamical downscaling / GCM-driven.** Uses high-resolution RCMs or CAM-style models (e.g., HiRAM, NICAM, ICON) to simulate TC climatology explicitly. Most computationally expensive; used for climate change signal detection (Knutson et al., 2020).

**Wind field models.** Once track is simulated, wind speed must be determined at each exposure location:
- *Holland (1980)* parametric wind profile — the industry workhorse; single-vortex, symmetric.
- *Holland, Belanger & Fritz (2010)* — asymmetric extension with improved outer wind decay.
- *Chavas, Lin & Emanuel (2015)* — physics-based radial wind profile.
- *Vickery & Wadhera (2008)* — directional roughness decay model.

**Storm surge.** Increasingly coupled with wind models:
- *ADCIRC* (Luettich & Westerink) — finite-element coastal ocean model, widely validated for Gulf/Atlantic.
- *SLOSH* (Jelesnianski) — NOAA operational; coarser resolution.
- *Delft3D, SCHISM* — open-source alternatives.

**Inland flooding from TC.** Coupled hydrologic-hydraulic models; growing importance post-Harvey (2017) and Ida (2021).

#### 2.1.2 Key Literature — TC

- Emanuel, K., Ravela, S., Vivant, E., & Risi, C. (2006). "A statistical-deterministic approach to hurricane risk assessment." *BAMS*, 87(3), 299–314.
- Vickery, P.J., et al. (2000). "Simulation of Hurricane Risk in the U.S. Using Empirical Track Model." *ASCE Journal of Structural Engineering*, 126(10), 1222–1237.
- Knutson, T., et al. (2020). "Tropical cyclones and climate change assessment." *BAMS*, 101(3), E303–E322. [**Definitive climate-TC assessment**]
- Holland, G.J. (1980). "An analytic model of the wind and pressure profiles in hurricanes." *Monthly Weather Review*, 108(8), 1212–1218.
- Chavas, D.R., Lin, N., & Emanuel, K. (2015). "A model for the complete radial structure of the tropical cyclone wind field." *Journal of the Atmospheric Sciences*, 72(9), 3647–3662.
- Lin, N., et al. (2010). "Risk assessment of hurricane storm surge for New York City." *JGR-Atmospheres*, 115(D18).
- Bhatia, K., et al. (2018). "Projected response of tropical cyclone intensity and intensification in a global climate model." *Journal of Climate*, 31(20), 8281–8303.
- Sobel, A.H., et al. (2016). "Human influence on tropical cyclone intensity." *Science*, 353(6296), 242–246.

#### 2.1.3 (Re)Insurance-Specific TC References

- Huang, Z., et al. (2001). "Estimating future costs of hurricane damage." *Natural Hazards Review*, 2(4), 171–185.
- AIR Worldwide (2018). *Sensitivity Analysis of Hurricane Loss Model Results*. AIR Technical Report.
- Guy Carpenter (annual). *World Catastrophe Reinsurance Market Report*. [Track pricing and cedant loss experience]

---

### 2.2 Extratropical Cyclones and European Windstorm

**Physical modelling approaches:**
- Reanalysis-driven stochastic event sets (ERA5-based, 1940–present) — currently the most data-rich approach.
- *Pinto et al. (2007)* — clustering of ETC events; XWS dataset (Roberts et al., 2014).
- Track density and severity distribution models using pressure-gradient wind.

**Key literature:**
- Roberts, J.F., et al. (2014). "The XWS open access catalogue of extreme European windstorms from 1979–2012." *Natural Hazards and Earth System Sciences*, 14(9), 2487–2501.
- Schwierz, C., et al. (2010). "Modelling European winter wind storm losses in current and future climate." *Climatic Change*, 101(3–4), 485–514.
- Leckebusch, G.C., et al. (2006). "Analysis of frequency and intensity of European winter storm events." *Climate Research*, 31(1), 59–74.
- Klawa, M., & Ulbrich, U. (2003). "A model for the estimation of storm losses and the identification of severe winter storms." *Natural Hazards and Earth System Sciences*, 3(6), 725–732.

---

### 2.3 Riverine and Pluvial Flooding

Flood is the costliest peril globally by economic loss (EM-DAT) and among the most rapidly growing for insured loss. A GUCM flood module must address:

**Hydrological modelling:**
- Catchment rainfall-runoff transformation (HBV, VIC, mHM, PCR-GLOBWB).
- Global flood models: *LISFLOOD-FP* (Bates & De Roo, 2000) — shallow water; *CaMa-Flood* (Yamazaki et al., 2011) — continental scale; *GloFAS* (Copernicus Emergency Management Service) — global operational forecast system.

**Hydraulic modelling:**
- 1D: HEC-RAS (USACE); ISIS/Flood Modeller (JBA/Jacobs).
- 2D: *TUFLOW*, *MIKE FLOOD*, *Delft3D*, *LISFLOOD-FP* (2D version).
- Sub-grid and compound methods for pluvial (urban) flood.

**Probabilistic flood mapping:**
- Return period flood extent maps at global scale: *GloFRIS* (Ward et al., 2013), *GLOFRIS* v2, *JBA Global Flood Map*, *Fathom Global* (Sampson et al., 2015 — 90m resolution, 1:5 to 1:1000 RP).

**Key literature — Flood:**
- Bates, P.D., & De Roo, A.P.J. (2000). "A simple raster-based model for flood inundation simulation." *Journal of Hydrology*, 236, 54–77.
- Sampson, C.C., et al. (2015). "A high-resolution global flood hazard model." *Water Resources Research*, 51(9), 7358–7381. [**Fathom Global — industry-standard open reference**]
- Wing, O.E.J., et al. (2017). "Validation of a 30m resolution flood hazard model of the conterminous United States." *Water Resources Research*, 53(9), 7968–7986.
- Winsemius, H.C., et al. (2016). "Global drivers of future river flood risk." *Nature Climate Change*, 6(4), 381–385.
- Ward, P.J., et al. (2013). "Assessing flood risk at the global scale." *Global Environmental Change*, 23(6), 1774–1786.
- Yamazaki, D., et al. (2011). "A physically based description of floodplain inundation dynamics." *Water Resources Research*, 47(4).
- Smith, A., et al. (2015). "Assessing uncertainty in current and future floodplain mapping." *Advances in Water Resources*, 86, 233–244.
- Merz, B., et al. (2010). "Flash floods in China." *Hydrological Processes*, 24(21), 2958–2963.
- Muis, S., et al. (2016). "A global reanalysis of storm surges and extreme sea levels." *Nature Communications*, 7, 11969.

---

### 2.4 Convective Storms and Hail

Hail and severe convective storms (SCS) are the fastest-growing insured loss category in the US and Europe. Key modelling challenges:

- Short observational record; high spatial variability.
- Coupling of convective-allowing NWP models with hail kinetic energy / MESH (Maximum Estimated Size of Hail) products.
- **NEXRAD-based hail climatologies** (e.g., Cintineo et al., 2012) and **ESWD** (European Severe Weather Database).
- Hail vulnerability functions are particularly uncertain — depends on car vs. roof material.

**Key literature — Convective / Hail:**
- Changnon, S.A. (1999). "Data and approaches for determining hail risk in the contiguous United States." *Journal of Applied Meteorology*, 38(12), 1730–1739.
- Brooks, H.E., et al. (2003). "Proximity soundings for severe convection." *Atmospheric Research*, 67–68, 73–96.
- Kunkel, K.E., et al. (2013). "Monitoring and understanding trends in extreme storms." *BAMS*, 94(4), 499–514.
- Prein, A.F., & Holland, G.J. (2018). "Global estimates of damaging hail hazard." *Weather and Climate Extremes*, 22, 10–23.
- Allen, J.T., et al. (2017). "Severe thunderstorm occurrence at hemispheric scales." *Nature Climate Change*, 7(2), 105–110.
- Swiss Re Institute (2022). *Natural catastrophes and insured losses in 2021*. Sigma No. 1/2022.

---

## 3. Geophysical Perils

> **GUCM-H scope note (read first).** The geophysical perils reviewed in this section — earthquake, tsunami, and volcanic eruption — are major drivers of insured and economic catastrophe loss and are essential context for any complete catastrophe-modelling discipline. They are **out of scope for the v1.0 Global Unified Catastrophe Model hazard module (GUCM-H)** because they are not meteorological/hydrological perils and cannot be generated from the shared ERA5 NWP conditioning backbone that defines the GUCM-H architecture. The literature reviewed below is preserved in full for three reasons: (i) to keep the review comprehensive across the catastrophe-modelling discipline; (ii) to document the open seismic infrastructure (GEM OpenQuake, USGS NSHM, ESRM20) that GUCM-H users should pair with the meteorological hazard outputs at the exposure/loss aggregation stage if they need a portfolio view that includes earthquake; and (iii) to preserve a future-extensibility reading list should a separately governed seismic module ever be added alongside the GUCM-H. None of the methods reviewed in Section 3 are implemented inside the GUCM-H pipeline.

### 3.1 Earthquake

Earthquake is the prototypical peril for probabilistic cat modelling — PSHA (Probabilistic Seismic Hazard Analysis) predates modern cat modelling by two decades and forms the technical backbone of all commercial EQ models.

#### 3.1.1 Seismic Hazard — PSHA Framework

The Cornell-McGuire framework (Cornell, 1968; McGuire, 1976) remains the standard PSHA approach:

1. **Seismic source characterisation (SSC):** Define fault and area source zones with recurrence rates (Gutenberg-Richter or characteristic earthquake models).
2. **Ground motion prediction equations (GMPEs):** Predict intensity measure (PGA, Sa) as a function of magnitude, distance, and site condition (Vs30). Major GMPE families: *Campbell-Bozorgnia (2014)*, *Boore-Stewart-Seyhan-Atkinson (2014)*, *Chiou-Youngs (2014)* — the NGA-West2 suite. For subduction zones: *Abrahamson et al. (2016)* (BC Hydro), *Zhao et al. (2006)*; for stable cratonic regions: *Atkinson-Boore (2006)*.
3. **Hazard integral:** Compute annual exceedance probability of intensity measure by integrating over all source contributions.
4. **Stochastic event set:** Disaggregate hazard into finite rupture scenarios for portfolio loss modelling.

**Tools:** OpenQuake Engine (GEM Foundation) — open-source PSHA; HAZUS-MH (FEMA) — US loss estimation; USGS hazard maps (Petersen et al., 2020).

#### 3.1.2 Rupture and Ground Motion Simulation

- **Finite fault modelling:** Somerville et al. (1999) slip heterogeneity models; Graves & Pitarka (2010) hybrid broadband simulation.
- **Physics-based simulation:** SW4 (LLNL), Specfem3D — computationally expensive but important for long-period site effects.
- **Site amplification:** Vs30 proxies (topographic slope — Wald & Allen, 2007; geology — Yong et al., 2012); basin depth correction; nonlinear site response.

#### 3.1.3 Secondary Perils — Liquefaction, Landslide, Fire Following

- **Liquefaction:** Zhu et al. (2017) global liquefaction hazard model (geomorphology + Vs30 proxy).
- **Earthquake-triggered landslides:** Nowicki Jessee et al. (2018) — global model using slope, geology, PGA.
- **Fire following earthquake (FFE):** Scawthorn (2008) — significant for dense urban areas; often 10–20% of EQ loss in Japan scenarios.

#### 3.1.4 Key Literature — Earthquake

- Cornell, C.A. (1968). "Engineering seismic risk analysis." *BSMSSA*, 58(5), 1583–1606. [**The foundational PSHA paper**]
- McGuire, R.K. (2004). *Seismic Hazard and Risk Analysis*. EERI Monograph. [**Definitive textbook**]
- Petersen, M.D., et al. (2020). "The 2018 update of the US National Seismic Hazard Model." *Earthquake Spectra*, 36(1_suppl), 5–41.
- Pagani, M., et al. (2014). "OpenQuake engine: An open hazard (and risk) software for the global earthquake model." *Seismological Research Letters*, 85(3), 692–702.
- Crowley, H., et al. (2021). "The European Seismic Risk Model (ESRM20)." *Earthquake Spectra*, 37(4), 2481–2513.
- Boore, D.M., et al. (2014). "NGA-West2 equations for predicting PGA, PGV, and 5% damped PSA." *Earthquake Spectra*, 30(3), 1057–1085.
- Silva, V., et al. (2020). "The Global Earthquake Model (GEM) Seismic Hazard Map." *Earthquake Spectra*, 36(1_suppl), 79–110.
- Zhu, J., et al. (2017). "A geospatial liquefaction model for rapid response." *Earthquake Spectra*, 33(4), 1479–1490.
- Nowicki Jessee, M.A., et al. (2018). "A global empirical model for near-real-time assessment of seismically induced landslides." *Journal of Geophysical Research: Earth Surface*, 123(8), 1835–1859.

---

### 3.2 Tsunami

Tsunami modelling is critical for Pacific Rim and Indian Ocean coastal portfolios.

**Hazard components:**
- **Source characterisation:** Subduction zone fault slip models (e.g., Cascadia, Nankai, Chile); submarine landslide sources.
- **Wave propagation:** MOST (Titov & Synolakis, 1998), COMCOT, GeoClaw (LeVeque et al.) — shallow water equations on adaptive grids.
- **Inundation and runup:** Requires high-resolution (≤10m) coastal DEMs; nonlinear wave interaction with topography.
- **Probabilistic Tsunami Hazard Analysis (PTHA):** Analogous to PSHA; pioneered by Geist & Parsons (2006), advanced by Burbidge et al. (2008) for Australia, Davies et al. (2017) — comprehensive global PTHA.

**Key literature — Tsunami:**
- Titov, V., & Synolakis, C. (1998). "Numerical modeling of tidal wave runup." *Journal of Waterway, Port, Coastal, and Ocean Engineering*, 124(4), 157–171.
- Geist, E.L., & Parsons, T. (2006). "Probabilistic analysis of tsunami hazards." *Natural Hazards*, 37(1–2), 277–314.
- Davies, G., et al. (2017). "A global probabilistic tsunami hazard assessment." *Natural Hazards and Earth System Sciences*, 17(7), 1223–1244. [**Most comprehensive global PTHA**]
- Goda, K., et al. (2014). "Uncertainty quantification of tsunami inundation in Kuroshio, Kochi Prefecture, Japan." *Coastal Engineering Journal*, 56(1).
- Makinoshima, F., et al. (2020). "Propagation of uncertainty in a tsunami-hazard model." *Natural Hazards and Earth System Sciences*, 20(12), 3359–3378.

---

### 3.3 Volcanic Eruption

A critically undermodelled peril for (re)insurance, with increasing relevance post-Hunga Tonga (2022) and La Palma (2021).

**Hazard components:**
- Tephra fall: TEPHRA2 (Bonadonna et al.), TephraProb probabilistic tool.
- Pyroclastic density currents (PDC): *Titan2D* (Pitman et al.); *VolcFlow*.
- Lava flows: FLOWGO, DOWNFLOW, *MrLava-Loba*.
- Lahars and volcanic tsunamis.
- **PVHA (Probabilistic Volcanic Hazard Assessment):** Newhall & Hoblitt (2002) event trees; Jenkins et al. (2012); Marzocchi et al. (2012).

**Key literature — Volcano:**
- Sparks, R.S.J., et al. (2013). "A new global database of volcanoes and their holocene eruption histories." *Bulletin of Volcanology*. [GVP / Smithsonian basis]
- Jenkins, S.F., et al. (2012). "Probabilistic volcanic hazard assessment for eruption recurrence." *JVGR*, 247–248, 119–133.
- Global Volcano Model: https://globalvolcanomodel.org
- Loughlin, S.C., et al. (2015). *Global Volcanic Hazards and Risk*. Cambridge University Press.
- Pyle, D.M. (2016). "What can we learn from records of past eruptions to better prepare for the future?" *Geological Society Special Publication*, 437(1), 445–468.

---

## 4. Climate-Driven and Emerging Perils

### 4.1 Wildfire

Wildfire has become a top-5 insured loss peril in the US West, Australia, and Southern Europe. Modelling challenges: behaviour is driven by fuel (vegetation), weather (Fire Weather Index), and ignition source.

**Key models:**
- **Rothermel fire spread model** — empirical; underpins FARSITE (Andrews, 2014) and most operational tools.
- **Phoenix RapidFire** (Australia) — dynamic weather-fire coupling.
- **ML-based fire risk:** Random forest and gradient boosting models on satellite-derived NDVI, fuel moisture, wind.
- **Ember (firebrands):** Critical for structure ignition; Mell et al. (2010) WUI fire spread model.

**Key literature — Wildfire:**
- Rothermel, R.C. (1972). *A Mathematical Model for Predicting Fire Spread in Wildland Fuels*. USDA Forest Service Research Paper INT-115.
- Finney, M.A. (1998). *FARSITE: Fire Area Simulator—Model Development and Evaluation*. USDA Research Paper RMRS-RP-4.
- Nauslar, N.J., et al. (2018). "Structure, lightning, and human factors in large wildfires." *Forests*, 9(1), 7.
- Knorr, W., et al. (2016). "Role of lightning as a natural fire cause." *Climatic Change*, 137(1–2), 15–26.
- Abatzoglou, J.T., & Williams, A.P. (2016). "Impact of anthropogenic climate change on wildfire across western US forests." *PNAS*, 113(42), 11770–11775. [**Key attribution paper**]
- Syphard, A.D., et al. (2017). "The relative importance of climate and housing in determining wildfire risk." *Global Environmental Change*, 46, 85–94.
- Sadegh, M., et al. (2018). "Multi-hazard scenarios for analysis of compound extreme events." *Geophysical Research Letters*, 45(11), 5470–5480.

---

### 4.2 Drought

Drought is a slow-onset peril with major (re)insurance relevance through agricultural covers, business interruption, and parametric triggers.

**Hazard metrics:**
- **Meteorological drought:** SPI (Standardised Precipitation Index — McKee et al., 1993); PDSI (Palmer Drought Severity Index).
- **Agricultural drought:** NDVI anomaly; Soil Water Index (SWI); SMAP soil moisture.
- **Hydrological drought:** Streamflow percentile; groundwater level.
- **Compound drought-heat events:** Growing research area (Zscheischler et al., 2017).

**Key literature — Drought:**
- McKee, T.B., et al. (1993). "The relationship of drought frequency and duration to time scales." *Proc. 8th Conference on Applied Climatology*. [SPI definition paper]
- Dai, A. (2013). "Increasing drought under global warming in observations and models." *Nature Climate Change*, 3(1), 52–58.
- Sheffield, J., & Wood, E.F. (2008). "Projected changes in drought occurrence under future global warming." *Journal of Climate*, 21(22), 5979–6006.
- Trenberth, K.E., et al. (2014). "Global warming and changes in drought." *Nature Climate Change*, 4(1), 17–22.
- Zscheischler, J., & Seneviratne, S.I. (2017). "Dependence of drivers affects risks associated with compound events." *Science Advances*, 3(6), e1700263.

---

### 4.3 Sea-Level Rise and Coastal Inundation

Critical for long-tail liability, property portfolios in coastal zones, and parametric triggers.

**Hazard components:**
- Global mean sea-level rise (GMSLR) projections by SSP scenario (IPCC AR6 WG1, Fox-Kemper et al., 2021).
- **Regional sea-level rise (RSLR):** GMSLR + glacial isostatic adjustment + dynamic ocean effects + subsidence.
- **Extreme sea levels:** Storm surge + wave setup + tidal interaction (Muis et al., 2016); coastal flood return periods.
- **Dynamic coastal change:** Barrier erosion; beach morphodynamics (XBeach model).

**Key literature — SLR:**
- Oppenheimer, M., et al. (2019). Chapter 4 in *IPCC Special Report on the Ocean and Cryosphere (SROCC)*. [**Definitive SLR risk chapter**]
- Fox-Kemper, B., et al. (2021). "Ocean, Cryosphere and Sea Level Change." In *IPCC AR6 WG1*, Chapter 9.
- Kopp, R.E., et al. (2014). "Probabilistic 21st and 22nd century sea-level projections at a global network of tide-gauge sites." *Earth's Future*, 2(8), 383–406.
- Muis, S., et al. (2016). "A global reanalysis of storm surges and extreme sea levels." *Nature Communications*, 7, 11969.
- Hinkel, J., et al. (2014). "Coastal flood damage and adaptation costs under 21st century sea-level rise." *PNAS*, 111(9), 3292–3297.
- Vousdoukas, M.I., et al. (2018). "Climatic and socioeconomic controls of future coastal flood risk in Europe." *Nature Climate Change*, 8(9), 776–780.

---

### 4.4 Compound and Cascading Events

A rapidly developing research area of direct relevance to a GUCM — these are events where multiple hazards coincide or interact, producing losses greater than the sum of parts.

**Typology (Zscheischler et al., 2020):**
1. Multivariate compound events (co-occurrence of extreme variables, e.g., wind + rain).
2. Temporally compounding events (successive events, e.g., back-to-back hurricanes).
3. Spatially compounding events (simultaneous extremes in multiple regions).
4. Cascading events (one hazard triggers another, e.g., EQ → tsunami → landslide → fire).

**Key literature:**
- Zscheischler, J., et al. (2020). "A typology of compound weather and climate events." *Nature Reviews Earth & Environment*, 1, 333–347. [**Must-read framework paper**]
- Leonard, M., et al. (2014). "A compound event framework for understanding extreme impacts." *WIREs Climate Change*, 5(1), 113–128.
- Hendry, A., et al. (2019). "Assessing the characteristics of recent compound flood events in Europe." *Natural Hazards*, 19(7), 1669–1688.
- Ridder, N.N., et al. (2022). "Global hotspots for the occurrence of compound events." *Nature Communications*, 13, 5777.
- De Luca, P., et al. (2020). "Concurrent 2018 Iberian heatwave and record wildfires." *Earth's Future*, 8(3), e2019EF001320.

---

## 5. Exposure Module

> **GUCM-H scope note (read first).** Exposure modelling is **out of scope for the GUCM-H hazard module**. The literature reviewed below is preserved as a future-work reference set for any downstream composition project (a v2.0 successor effort or a third-party module that consumes GUCM-H hazard outputs). Nothing in Section 5 is implemented inside the GUCM-H pipeline; the GUCM-H produces hazard intensity surfaces only and does not maintain exposure inventories, OED-compatible portfolios, or building-stock projections.

The quality of exposure data is frequently the binding constraint on cat model accuracy.

### 5.1 Global Exposure Databases

- **Open Exposure Data (OED):** Lloyd's Market Association standard; defines location, construction class, occupancy, value, and policy conditions in a vendor-neutral schema. The de facto open standard for (re)insurance. https://github.com/OasisLMF/OED
- **Global Earthquake Model (GEM) Exposure:** Building inventory at country level; classified by construction material, height, and vintage. Used in ESRM20 and global GEM risk model.
- **PCRAFI (Pacific Catastrophe Risk Assessment and Financing Initiative):** Detailed exposure for Pacific island states.
- **NASA SEDAC:** LandScan Global Population Database; GPW (Gridded Population of the World); global urban footprint datasets.

### 5.2 High-Resolution Built Environment Modelling

- **Building footprint data:** Microsoft Building Footprints (OSM-derived, ~1 billion buildings globally); Google Open Buildings; EUBUCCO (European building stock).
- **Height estimation:** ICESat-2 lidar; Sentinel-1 InSAR-based methods; deep learning from VHR imagery.
- **Construction attribution:** EMCA (Earthquake Model Central Asia) taxonomy; GEM taxonomy (Brzev et al., 2013); HAZUS occupancy mapping.

### 5.3 Agricultural and Infrastructure Exposure

- **Crop exposure:** SPAM (Spatial Production Allocation Model) — crop-specific value by grid cell; FAO GAEZ.
- **Critical infrastructure:** OpenStreetMap; GRUMP (Global Rural-Urban Mapping Project).
- **Energy infrastructure:** Global Power Plant Database (WRI); pipeline GIS datasets.

### 5.4 Exposure Evolution and Future Scenarios

- SSP-consistent exposure growth: Shared Socioeconomic Pathways project urban development and building stock evolution.
- **Key reference:** Bjarnadottir, S., et al. (2011). "Regional loss estimation due to earthquake." *Natural Hazards*, 59(1), 119–143. [Exposure growth modelling]

---

## 6. Vulnerability and Fragility Module

> **GUCM-H scope note (read first).** Vulnerability modelling — fragility curves, mean damage ratios, claims-calibrated impact functions, multi-hazard fragility — is **out of scope for the GUCM-H hazard module**. The literature reviewed below is preserved as a future-work reference set for downstream composition. Nothing in Section 6 is implemented inside the GUCM-H pipeline; the GUCM-H emits hazard intensity surfaces only, and downstream consumers must supply or compose with their own (or a separately published) vulnerability layer.

### 6.1 Structural Fragility Curves

Fragility curves express P(damage state ≥ d | intensity measure) and are the core of the vulnerability module.

**Derivation methods:**
- **Empirical:** Derived from post-event damage surveys (e.g., USGS ShakeMap + FEMA damage claims; Katrina claims data). Gold standard when available; spatially and typologically limited.
- **Analytical:** Nonlinear FEM analysis (NLTHA) of structural archetypes. Computationally intensive; generalisable.
- **Expert judgement:** Delphi method; HAZUS default curves.
- **Hybrid:** Combine analytical backbone with empirical calibration.

**Key databases:**
- **HAZUS:** US-centric; EQ, wind, flood fragility curves for >30 building types.
- **GEM Vulnerability:** Global set; EQ-focused.
- **SYNER-G:** European EQ vulnerability.
- **World Housing Encyclopedia (WHE):** EERI/IAEE; qualitative typology data.

### 6.2 Wind Vulnerability Functions

- **Mean Damage Ratio (MDR) vs. wind speed:** Typically lognormal CDF.
- *Pinelli et al. (2004)* — Florida Public Hurricane Loss Model fragility curves.
- *Vickery et al. (2009)* — HAZUS-MH Hurricane model; roof-to-wall connections.
- *Ellingwood et al. (2004)* — ASCE 7 wind load probability.
- Secondary effects: debris impact; pressure; duration.

### 6.3 Flood Vulnerability

- Stage-damage curves: Loss as a function of inundation depth; content vs. structure loss.
- *Huizinga et al. (2017)* — **global flood depth-damage functions** (European Commission JRC). [**Most widely used global reference**]
- *Merz et al. (2010)* — FLEMOps model; multivariate functions for Germany.
- Velocity and duration are significant secondary variables, particularly for structures and infrastructure.

### 6.4 Multi-Hazard Vulnerability

An active research frontier: does sequential or simultaneous exposure to multiple hazards change damage functions?
- *Lagomarsino & Cattari (2014)* — seismic + flood interaction on masonry.
- *Nofal & van de Lindt (2020)* — multi-hazard fragility for wood-frame residential.
- *De Angeli, S., et al. (2022)* — A global multi-hazard risk dataset and vulnerability functions. *Scientific Data*, 9, 435.

### 6.5 Business Interruption and Non-Physical Losses

- BI is a major source of model uncertainty; correlation with physical damage is imperfect.
- *Kajitani & Tatano (2014)* — BI loss modelling for earthquake.
- *Swiss Re (2020)* — Pandemic and non-damage BI trends.

---

## 7. Financial and Loss Modelling

> **GUCM-H scope note (read first).** Financial loss modelling — deductibles, limits, attachment points, occurrence/aggregate covers, treaty logic, retrocession, EP curves, CAT-bond pricing — is **out of scope for the GUCM-H hazard module**. The GUCM-H produces no insured-loss number, no ground-up loss number, and no damage ratio. The literature reviewed below is preserved as a future-work reference set for downstream composition; the natural integration target is the Oasis Loss Modelling Framework or an equivalent open financial-analytics layer that consumes GUCM-H hazard outputs at portfolio time.

### 7.1 Ground-Up to Gross Loss Modelling

**The loss calculation chain in (re)insurance:**

```
Hazard intensity at location
      ↓
Damage ratio (from vulnerability function)
      ↓
Ground-up loss (GUL) = Damage ratio × Replacement value
      ↓
Gross loss (GL) = Apply deductibles, limits, sublimits, coinsurance
      ↓
Ceded loss = Apply reinsurance structure (XL, quota share, cat bond)
      ↓
Net loss = Gross - Ceded
```

**Sampling and secondary uncertainty:**
- Primary uncertainty: spatial variability of hazard; parameter uncertainty in vulnerability.
- Secondary uncertainty: financial model uncertainty; demand surge; coverage interpretation.
- *Quantil sampling methods:* Latin Hypercube Sampling (LHS); importance sampling for rare tail events.

### 7.2 Reinsurance Structures and Treaty Modelling

- **Excess-of-Loss (XL):** Per-occurrence and per-risk treaties; aggregate XL (stop-loss).
- **Quota Share (QS):** Proportional cession; important for capital management.
- **Cat Bonds and ILS:** Parametric triggers (wind speed, ground motion) or indemnity; modelling basis risk.
- **Reinstatements:** Sequential event modelling critical; annual aggregate EL treatment.

Key references:
- Strain, R.W. (Ed.) (1994). *Reinsurance*. The College of Insurance. [Classic practitioner reference]
- Lane, M.N. (Ed.) (2002). *Alternative Risk Strategies*. Risk Books.
- Cummins, J.D., & Weiss, M.A. (2009). "Convergence of insurance and financial markets." *Journal of Risk and Insurance*, 76(3), 493–545.

### 7.3 Probable Maximum Loss and Exceedance Probability

- **OEP (Occurrence Exceedance Probability):** Probability that the largest single-event loss in any year exceeds a threshold.
- **AEP (Aggregate Exceedance Probability):** Probability that total annual losses exceed a threshold.
- **TVaR / CVaR:** Tail Value at Risk — more informative than VaR for capital allocation.
- **Return period losses:** 100, 200, 250, 500-year losses commonly reported; Solvency II 200-year standard.

### 7.4 Capital Adequacy Frameworks

- **Solvency II (EU):** SCR = 99.5th percentile 1-year VaR; uses standard formula or internal model. Cat risk sub-module specified in Delegated Regulation (EU) 2015/35.
- **Lloyd's RDS (Realistic Disaster Scenarios):** 10 mandatory scenarios (e.g., LA EQ, Gulf TC) plus optional; modelled net loss vs. capacity benchmark.
- **NAIC/AM Best:** US; uses BCAR (Best's Capital Adequacy Ratio); net PML benchmarks.
- **Rating agency models:** S&P Capital Model; Fitch Prism.
- **EIOPA climate stress test (2022):** Physical risk (acute + chronic) stress scenarios. See EIOPA (2022). *2022 EIOPA Insurance Climate Stress Test*.

---

## 8. Correlation, Dependence, and Portfolio Aggregation

### 8.1 Intra-Peril Spatial Correlation

Event-level spatial correlation in ground motion, wind speed, or flood depth is critical for portfolio loss — uncorrelated assumptions dramatically underestimate aggregate loss variance.

**Ground motion spatial correlation:**
- *Jayaram & Baker (2009)* — semivariogram approach; validated for NGA-West2.
- *Goda & Hong (2008)* — Markov random field approach.
- **Within-event residuals** modelled with spatially correlated random fields (Gaussian).

**Wind field spatial correlation:** Implicit in physical wind field models (Holland, Chavas); analytically modelled in reduced-form stochastic approaches.

**Flood spatial correlation:** Driven by catchment structure; high along river networks, lower across watersheds.

### 8.2 Inter-Peril Dependence

Between-peril correlation arises from:
- **Meteorological forcing:** TC produces wind AND surge AND inland flood. These are not independent.
- **Compound climate drivers:** ENSO mediates TC frequency (Atlantic/Pacific), bushfire, and drought simultaneously.
- **Cascading physical processes:** EQ → tsunami; EQ → fire following; TC → landslide.

**Approaches:**
- Physical coupling (most rigorous; computationally expensive).
- Statistical dependence modelling (copulas; Kendall's tau / Spearman's rho).
- Scenario-based: define multi-peril scenarios for capital stress testing.

### 8.3 Copula Approaches and Tail Dependence

- **Gaussian copula:** Linear correlation; underestimates tail co-movement (the lesson of 2008 credit crisis; relevant to cat).
- **Student-t copula:** Symmetric tail dependence; better for extreme events.
- **Archimedean copulas:** Clayton (lower-tail); Gumbel (upper-tail); Frank (symmetric).
- **Vine copulas:** Flexible multivariate dependence via pair-copula decompositions; best for high-dimensional portfolios.

Key references:
- Joe, H. (1997). *Multivariate Models and Dependence Concepts*. Chapman & Hall.
- Nelsen, R.B. (2006). *An Introduction to Copulas*, 2nd ed. Springer.
- Aas, K., et al. (2009). "Pair-copula constructions of multiple dependence." *Insurance: Mathematics and Economics*, 44(2), 182–198.
- Pitt, M., et al. (2006). "Efficient Bayesian inference for Gaussian copula regression models." *Biometrika*, 93(3), 537–554.
- Kabluchko, Z., & Schlather, M. (2010). "Ergodic properties of max-infinitely divisible processes." *Stochastic Processes and Applications*, 120(3), 281–295.

### 8.4 Portfolio Aggregation Methods

- **Monte Carlo simulation:** Industry standard; 10,000–1,000,000 years; computationally tractable with modern HPC.
- **Analytical FFT methods:** Panjer recursion; Esscher approximation; useful for benchmarking.
- **Importance sampling:** Concentrates simulation effort in the tail; Glasserman et al. (1999).
- **Quasi-Monte Carlo (QMC):** Sobol sequences; faster convergence than MC for smooth integrands.

---

## 9. Uncertainty Quantification and Model Validation

### 9.1 Aleatory vs. Epistemic Uncertainty

- **Aleatory (irreducible):** Natural randomness — which earthquake ruptures next year; which TC intensifies; represented by the width of the stochastic event set distribution.
- **Epistemic (reducible with data):** Model and parameter uncertainty — which GMPE is correct; what is the correct MDR function. Represented by logic trees (hazard) and sensitivity analyses (vulnerability).

Key framework:
- *Bommer & Scherbaum (2008)* — treatment of epistemic uncertainty in PSHA logic trees.
- *Abrahamson & Bommer (2005)* — probability and uncertainty in seismic hazard.
- *Marzocchi & Jordan (2014)* — testing probabilistic earthquake models.

### 9.2 Sensitivity Analysis

- **One-at-a-time (OAT):** Simple; misses interactions.
- **Morris screening:** Identifies important parameters cheaply.
- **Sobol indices (variance-based):** Rigorous; decomposes output variance into contributions from each input parameter. Standard for high-stakes cat model validation.
- *Saltelli, A., et al. (2008). Global Sensitivity Analysis: The Primer*. Wiley.

### 9.3 Model Validation

**Approaches for cat model validation:**
- **Historical event validation:** Reproduce observed insured losses from calibrated historical events; compare to reported industry loss indices (PCS, PERILS AG, CATDAT).
- **Out-of-sample testing:** Withhold recent events; test predictive skill.
- **Peer benchmarking:** Compare OEP/AEP curves against RMS, AIR, KCC outputs for identical portfolios.
- **Back-testing against actual portfolio experience:** Compare modelled EL to multi-year average observed losses; requires stationary exposure and sufficient record.
- **Brier Score / CRPSS:** Probabilistic skill scores for hazard forecast validation.

Key references:
- Pielke, R.A., et al. (2008). "Normalized hurricane damage in the United States." *Natural Hazards Review*, 9(1), 29–42.
- PERILS AG: European industry loss data. https://www.perils.org
- PCS (Property Claim Services): US industry loss estimates.
- Yin, J., et al. (2021). "Global multi-hazard exposure database: Benchmarking against historical loss data." *Earth's Future*, 9(10).

### 9.4 Uncertainty in Financial Modelling

- **Demand surge:** Post-event inflation in repair costs; poorly modelled; typically 10–30% uplift applied parametrically.
- **Coverage uncertainty:** Contract wording ambiguity (e.g., anti-concurrent causation clauses, flood exclusions).
- **Claims development:** IBNR (Incurred But Not Reported) lags are significant for slow-onset perils.

---

## 10. Climate Change Integration

### 10.1 Framework for Climate-Adjusted Cat Modelling

Three time horizons matter for (re)insurance:
1. **Near-term (0–10 years):** Driven by internal variability; ENSO, AMO, PDO matter more than forced trends. Seasonal forecast integration is relevant.
2. **Medium-term (10–30 years):** Emerging forced trends detectable; relevant for long-tail lines and retrocession pricing.
3. **Long-term (30–100 years):** SSP scenario-dependent; relevant for reserve adequacy, property valuations, infrastructure underwriting.

### 10.2 IPCC AR6 Scenario Framework

The **Shared Socioeconomic Pathways (SSPs)** with associated Representative Concentration Pathways (RCPs) define the forcing scenarios:

| Scenario | Warming by 2100 (°C, likely range) | Description |
|---|---|---|
| SSP1-1.9 | 1.0–1.8 | Very low emissions; Paris-aligned |
| SSP1-2.6 | 1.3–2.4 | Low emissions |
| SSP2-4.5 | 2.1–3.5 | Intermediate; current policy trajectory |
| SSP3-7.0 | 2.8–4.6 | High emissions; increased regional inequality |
| SSP5-8.5 | 3.3–5.7 | Very high; fossil fuel intensive |

**Key references:**
- IPCC AR6 WGI (2021). *Physical Science Basis*. Cambridge University Press. [**Essential; 2391 pages**]
- O'Neill, B.C., et al. (2017). "The roads ahead: Narratives for shared socioeconomic pathways." *Global Environmental Change*, 42, 169–180.
- Hausfather, Z., & Peters, G.P. (2020). "Emissions — the 'business as usual' story is misleading." *Nature*, 577, 618–620.

### 10.3 Peril-Specific Climate Trends

| Peril | Direction | Confidence | Key Reference |
|---|---|---|---|
| TC intensity | Increase (% Cat 4/5) | High | Knutson et al. (2020) |
| TC frequency | Decrease globally, uncertain regionally | Medium | Knutson et al. (2020) |
| TC precipitation | Increase (~10–15% at 2°C) | High | Patricola & Wehner (2018) |
| European windstorm | Poleward shift; uncertain intensity | Low-Medium | Feser et al. (2015) |
| Flood (extreme precip) | Increase (intensification) | High | Fischer & Knutti (2016) |
| Wildfire weather | Increase (fire weather index) | High | Abatzoglou & Williams (2016) |
| Drought | Increase in subtropics | High | Dai (2013) |
| Hail | Mixed; increased atmospheric instability | Low | Prein & Holland (2018) |
| SLR / coastal flood | Increase, scenario-dependent | Very High | IPCC SROCC |

### 10.4 Non-Stationarity in Cat Modelling

- **Historical record assumption violation:** Traditional cat models assume stationarity; climate change violates this.
- **Time-varying hazard rates:** Annual probability of exceedance shifts with each year of warming.
- **Bayesian updating frameworks:** Incorporating observational data + climate projections into hazard rate estimation.
- Key reference: *Salas, J.D., & Obeysekera, J. (2014).* "Revisiting the concepts of return period and risk for nonstationary hydrologic extreme events." *Journal of Hydrologic Engineering*, 19(3), 554–568.

---

## 11. Computational and AI/ML Methods

### 11.1 High-Performance Computing in Cat Modelling

- **Stochastic event sets:** 10,000–1,000,000 year simulation requires parallel computing. GPU acceleration for finite difference wave/hydraulic models.
- **Platforms:** AWS, Azure, Google Cloud for elastic HPC; MPI-based distributed memory parallelism for physics models.
- **Oasis LMF** uses Celery + RabbitMQ distributed task queuing; supports cluster-scale deployment.

### 11.2 Machine Learning for Hazard Emulation

**Surrogate / emulator models** replace expensive physics-based simulations with fast ML approximations:
- **Gaussian Process emulators:** Uncertainty-aware; widely used in climate model emulation (Rasmussen & Williams, 2006).
- **Neural network surrogates:** Deep learning for storm surge (Jia et al., 2016; Resio & Irish, 2015).
- **Random forests / GBM:** Rapid hazard mapping from atmospheric predictors.
- **Physics-informed neural networks (PINNs):** Embedding physical constraints in NN loss functions.

**TC track emulation:** *Lee et al. (2018)* — deep learning track model; *Rüttgers et al. (2019)* — GAN-based TC intensity.

**Earthquake ground motion emulation:** *Paolucci et al. (2018)* — physics-based broadband simulation via ML; *Withers et al. (2020)*.

### 11.3 Deep Learning for Vulnerability Estimation

- **Computer vision for building damage assessment:** CNNs applied to pre/post-event satellite imagery (SpaceNet, xBD dataset, FDNY).
- **xBD dataset:** 850,000+ labeled building footprints from 19 disaster events (Gupta et al., 2019). [**Key benchmark dataset**]
- **Building attribute extraction:** Rooftop classification, construction material estimation from street-view imagery (Levitt et al., 2022).

### 11.4 Probabilistic Event Set Generation via ML

- **Generative models for synthetic storm tracks:** GANs and VAEs applied to TC trajectory generation.
- **Stochastic field generation:** Variational autoencoders for generating spatially coherent hazard footprints consistent with physics (e.g., TC wind fields).
- Key reference: *Giffard-Roisin, S., et al. (2020).* "Tropical cyclone track forecasting using fused deep learning." *Geoscientific Model Development*, 13, 645–657.

### 11.5 Causal Inference and Explainability

- **SHAP (SHapley Additive exPlanations):** Decomposes ML model predictions; critical for regulatory transparency in (re)insurance model approval.
- **Counterfactual attribution:** Estimating the contribution of anthropogenic climate change to specific loss events (Diffenbaugh et al., 2017).

---

## 12. Data Sources, Standards, and Open Frameworks

### 12.1 Observational Hazard Datasets

| Dataset | Peril | Provider | Notes |
|---|---|---|---|
| IBTrACS | TC tracks | NOAA/WMO | Global; 1848–present |
| ERA5 | All met. | ECMWF | 1940–present; 31km resolution |
| CHIRPS | Precipitation | UCSB | 1981–present; 5km |
| GPM IMERG | Precipitation | NASA | 2000–present; 0.1° |
| USGS ShakeMap | EQ ground motion | USGS | Near-real-time |
| Global CMT | EQ source | Lamont-Doherty | Moment tensor catalog |
| ISC-GEM | EQ catalog | ISC | Historical; 1900–present |
| DART network | Tsunami | NOAA | Real-time deep ocean gauges |
| MODIS/VIIRS | Fire | NASA | Active fire detection |
| Global Flood Observatory | Flood | Dartmouth | Satellite-based flood mapping |
| CopernicusEMS | All | EU | Emergency mapping activations |

### 12.2 Loss and Claims Databases

| Database | Scope | Provider | Notes |
|---|---|---|---|
| NatCatSERVICE | Global economic + insured | Munich Re | Most comprehensive global |
| Sigma | Global insured | Swiss Re | Annual publication |
| EM-DAT | Global economic + human | CRED, UCLouvain | Free; 1900–present |
| CATDAT | Global | JDH Consulting | Detailed; behind subscription |
| PCS | US insured | Verisk | Peril-specific industry loss |
| PERILS AG | Europe insured | PERILS | Industry loss; EQ, wind, flood |
| SHELDUS | US economic | University of Arizona | County-level; 1960–present |
| GED (GDIS) | Global | Tellman et al. | Geocoded disaster impacts |

### 12.3 Industry Standards and Open Frameworks

- **OED (Open Exposure Data):** LMA/Oasis; the lingua franca for exposure in the London Market. Mandatory for Lloyd's syndicates from 2022.
- **Oasis LMF (Open Loss Modelling Framework):** Open-source platform (Apache 2.0); supports any peril; used by JBA, RMS partners, and academic groups. https://oasislmf.org
- **OpenQuake Engine (GEM):** Open-source PSHA and risk; Python; widely used in academic and government EQ risk. https://github.com/gem/oq-engine
- **GloFAS (Global Flood Awareness System):** Copernicus operational service; flood forecast for large rivers. https://www.globalfloods.eu
- **CLIMADA:** Open-source climate adaptation risk assessment platform (ETH Zürich); Python; multi-hazard. https://github.com/CLIMADA-project/climada_python
- **InaSAFE:** GIS-based impact assessment; integrates with QGIS.
- **RiskScape (NZ):** Multi-hazard; government-academic partnership.

### 12.4 Geospatial and Remote Sensing Data

- **SRTM / Copernicus DEM / FABDEM:** Terrain data; FABDEM (Hawker et al., 2022) removes buildings and vegetation for flood modelling — currently best available free global DEM.
- **ESA WorldCover / ESRI Land Cover:** 10m resolution land cover; critical for flood and wildfire exposure.
- **Google Earth Engine:** Cloud-based geospatial analysis platform; widely used for exposure derivation.

---

## 13. Research Gaps and Frontier Questions

Based on the literature synthesis, the following represent the most significant open questions and underserved areas for a GUCM targeting (re)insurance applications:

### 13.1 Hazard Gaps

1. **Compound TC-flood modelling at global scale.** Most existing models treat TC wind and TC-induced inland flooding as independent or sequential rather than fully coupled. The loss from Harvey (2017) demonstrated that flood, not wind, dominates in many events.

2. **Volcanic risk for (re)insurance.** Volcano is systematically undermodelled in commercial cat tools. No comprehensive global PVHA exists at the resolution required for portfolio loss estimation. Hunga Tonga (2022) exposed gaps in both tsunami and overpressure modelling.

3. **Hail at sub-kilometre resolution globally.** Hail observational records outside North America and Australia are insufficient. Reanalysis-based hail proxies have poor resolution and high uncertainty.

4. **Non-linear TC intensification.** Rapid Intensification (RI) remains the key forecasting challenge; stochastic models that do not reproduce RI distributions will underestimate tail loss.

5. **Permafrost thaw as a slow-onset physical risk.** Material to energy infrastructure; virtually absent from existing cat modelling frameworks.

### 13.2 Vulnerability Gaps

6. **Multi-hazard vulnerability functions.** Almost no empirical data exists on how structures perform when subjected to sequential or simultaneous hazard stresses (e.g., flood-weakened masonry under seismic excitation).

7. **Demand surge modelling.** The 20–40% cost inflation observed post-major events (e.g., post-Ian in Florida) is empirically documented but theoretically under-developed. Better demand surge models would reduce loss uncertainty significantly.

8. **Vulnerability of non-structural building systems.** Most fragility curves focus on structural failure; MEP (mechanical, electrical, plumbing) damage drives BI loss in commercial properties.

9. **Agricultural and supply chain vulnerability.** Agricultural cat models are primitive relative to property. Supply chain BI from compound events (flood + drought affecting the same supply chain across different regions simultaneously) is unaddressed.

### 13.3 Correlation and Aggregation Gaps

10. **Global inter-peril dependence quantification.** No authoritative, empirically grounded global correlation matrix for all peril pairs exists. Most models use simplifying assumptions (e.g., zero inter-peril correlation, or subjective expert-elicited matrices).

11. **Tail dependence under climate change.** Does the correlation between extreme events across perils increase with warming? Evidence suggests yes for compound drought-heat events; evidence is sparse for TC-flood coupling.

12. **Cyber-physical cascade modelling.** Cyber events triggered by or triggering physical catastrophe (e.g., SCADA failures post-hurricane) are becoming material; no unified framework exists.

### 13.4 Climate Change Gaps

13. **Near-term climate signal vs. inter-decadal variability.** For underwriting horizons of 1–5 years, separating the forced trend from AMO/PDO/ENSO variability is unresolved. This matters enormously for TC pricing.

14. **Physical risk to global supply chains.** Exposure and vulnerability of complex global supply chains to geographically dispersed but temporally compounding hazards is poorly characterised.

15. **Compound extreme event return periods under non-stationarity.** Classical return period concepts break down when the hazard distribution is non-stationary. New probabilistic frameworks are needed for regulatorily compliant capital modelling.

### 13.5 Methodological Gaps

16. **Emulator uncertainty quantification.** ML surrogates for hazard and vulnerability are increasingly used but lack rigorous uncertainty quantification frameworks comparable to ensemble-based physics models.

17. **Bayesian model averaging for multi-model hazard ensembles.** Logic tree weights in PSHA are typically subjective; formal Bayesian updating against observational data is rarely implemented.

18. **Open, peer-reviewed loss datasets.** Most cat model validation uses proprietary industry loss data. The lack of open, validated, geocoded claims data severely limits academic and regulator oversight.

---

## 14. Annotated Priority Reading List

The following is a tiered, annotated reading list for someone building or commissioning a GUCM in a (re)insurance context. Tier 1 items should be read before any modelling decisions are made.

### Tier 1 — Foundational / Must-Read

1. **Mitchell-Wallace, K., et al. (2017).** *Natural Catastrophe Risk Management and Modelling: A Practitioner's Guide.* Wiley-Blackwell.
   > The single best end-to-end reference for (re)insurance cat modelling. Covers all four modules, financial concepts, and model governance. Essential.

2. **McGuire, R.K. (2004).** *Seismic Hazard and Risk Analysis.* EERI Monograph MNO-10.
   > Definitive treatment of PSHA; methodology universally applicable as a template for hazard module design across perils.

3. **IPCC AR6 WGI (2021).** *Climate Change 2021: The Physical Science Basis.*
   > Essential for all climate-adjusted modelling. Chapters 9 (oceans/cryosphere/SLR), 11 (extreme events), and the Atlas are highest priority.

4. **Zscheischler, J., et al. (2020).** "A typology of compound weather and climate events." *Nature Reviews Earth & Environment*, 1, 333–347.
   > The framework paper for compound event thinking in a GUCM.

5. **Sampson, C.C., et al. (2015).** "A high-resolution global flood hazard model." *Water Resources Research*, 51(9), 7358–7381.
   > Fathom Global — defines the state of the art for global flood hazard mapping.

6. **Pagani, M., et al. (2014).** "OpenQuake engine." *Seismological Research Letters*, 85(3), 692–702.
   > OpenQuake is the open-source benchmark for earthquake hazard; understanding its design informs GUCM architecture.

7. **Nelsen, R.B. (2006).** *An Introduction to Copulas*, 2nd ed. Springer.
   > The mathematical foundation for all inter-peril and intra-peril dependence modelling.

8. **Grossi, P., & Kunreuther, H. (2005).** *Catastrophe Modeling: A New Approach to Managing Risk.* Springer.
   > Historical and conceptual foundation of the cat modelling industry.

### Tier 2 — Domain-Specific Deep Dives

9. **Emanuel, K., et al. (2006).** "A statistical-deterministic approach to hurricane risk assessment." *BAMS*, 87(3), 299–314.
   > The definitive TC stochastic track model for a physics-based approach.

10. **Knutson, T., et al. (2020).** "Tropical cyclones and climate change assessment." *BAMS*, 101(3), E303–E322.
    > Authoritative multi-model consensus on TC-climate change.

11. **Huizinga, J., et al. (2017).** *Global Flood Depth-Damage Functions.* European Commission JRC Technical Report EUR 28552 EN.
    > The only globally consistent flood vulnerability function set; free download from JRC.

12. **Davies, G., et al. (2017).** "A global probabilistic tsunami hazard assessment." *NHESS*, 17(7), 1223–1244.
    > Comprehensive global PTHA; model for how to structure probabilistic hazard analysis at global scale.

13. **Abatzoglou, J.T., & Williams, A.P. (2016).** "Impact of anthropogenic climate change on wildfire." *PNAS*, 113(42), 11770–11775.
    > Attribution study for wildfire-climate change; foundational for wildfire hazard trend modelling.

14. **Boore, D.M., et al. (2014).** "NGA-West2 equations for predicting PGA, PGV." *Earthquake Spectra*, 30(3), 1057–1085.
    > Industry-standard GMPEs; required for any EQ hazard implementation.

15. **Crowley, H., et al. (2021).** "The European Seismic Risk Model (ESRM20)." *Earthquake Spectra*, 37(4), 2481–2513.
    > Exemplary modern unified EQ hazard + exposure + vulnerability model.

16. **Kopp, R.E., et al. (2014).** "Probabilistic 21st and 22nd century sea-level projections." *Earth's Future*, 2(8), 383–406.
    > The probabilistic SLR framework used in most coastal flood risk studies.

17. **Aas, K., et al. (2009).** "Pair-copula constructions of multiple dependence." *Insurance: Mathematics and Economics*, 44(2), 182–198.
    > Vine copulas — the practical tool for multi-peril portfolio dependence.

18. **Saltelli, A., et al. (2008).** *Global Sensitivity Analysis: The Primer.* Wiley.
    > Essential for uncertainty quantification and model validation design.

### Tier 3 — Emerging Methods and Frontier Research

19. **Gupta, R., et al. (2019).** "Creating xBD: A dataset for assessing building damage." *CVPR Workshops.*
    > xBD benchmark dataset for ML-based damage assessment from satellite imagery.

20. **Giffard-Roisin, S., et al. (2020).** "Tropical cyclone track forecasting using fused deep learning." *GMD*, 13, 645–657.
    > ML emulation of TC tracks — a pointer to future GUCM hazard module design.

21. **Zhu, J., et al. (2017).** "A geospatial liquefaction model." *Earthquake Spectra*, 33(4), 1479–1490.
    > Global secondary EQ hazard; critical for GUCM secondary peril coverage.

22. **De Angeli, S., et al. (2022).** "A global multi-hazard risk dataset." *Scientific Data*, 9, 435.
    > Open multi-hazard vulnerability dataset — directly useful for GUCM vulnerability module.

23. **Salas, J.D., & Obeysekera, J. (2014).** "Revisiting return period and risk for nonstationary events." *Journal of Hydrologic Engineering*, 19(3), 554–568.
    > Framework for capital modelling under non-stationarity — a regulatory frontier.

24. **CLIMADA documentation and source code.** ETH Zürich. https://github.com/CLIMADA-project/climada_python
    > Best existing open-source multi-hazard framework; study its architecture before designing GUCM.

25. **EIOPA (2022).** *2022 EIOPA Insurance Climate Stress Test.* Frankfurt: EIOPA.
    > Defines current regulatory expectations for climate physical risk stress testing in European (re)insurance.

---

## Appendix A — Suggested Research Methodology

### A.1 Systematic Literature Review Protocol

For each hazard module, follow a structured review using:
- **Search engines:** Google Scholar, Scopus, Web of Science, NASA ADS (for climate science), SSRN (for insurance economics).
- **Search string template:** `"[peril]" AND ("catastrophe model" OR "hazard model" OR "loss model" OR "fragility") AND ("probabilistic" OR "stochastic")`.
- **Screening criteria:** Peer-reviewed; English; published 1990–2026; minimum 10 citations (except recent work).
- **PRISMA flow diagram:** Document inclusion/exclusion decisions transparently.

### A.2 Methodology Review Structure

For each sub-discipline, evaluate:

1. **Maturity level** (TRL 1–9 scale adapted for scientific models).
2. **Computational cost** (Fast / Moderate / Expensive).
3. **Uncertainty characteristics** (Dominant sources; quantified or not).
4. **Data requirements** (Publicly available / Proprietary / Sparse).
5. **Insurance applicability** (Direct / Indirect / Research only).
6. **Open-source implementations available** (Yes/No; which).

### A.3 Gap Analysis Framework

For each identified gap, characterise:
- **Impact on GUCM loss accuracy** (High / Medium / Low).
- **Feasibility of addressing within 3 years** (High / Medium / Low given current data and methods).
- **Recommended mitigation strategy** (Simplifying assumption / Sensitivity analysis / Future research sprint).

---

*Document version 1.0 — May 2026. Prepared for internal (re)insurance research use. All citations subject to verification against primary sources.*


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
The proposed GUCM methodology is a **hybrid statistical-dynamical-impact framework** organized into six layers: climate and weather conditioning, event generation, hazard footprint construction, selective ML refinement, exposure and vulnerability modelling, and financial loss analytics.[1][4]

This layered design is superior to a monolithic model because it permits each scientific function to be validated with appropriate evidence. Physical realism is concentrated where it matters most for large-scale dependence and causal structure. Parsimonious statistical and parametric models are used where they are already well established in catastrophe science. ML is constrained to narrower tasks where it can be benchmarked directly against higher-fidelity or better-understood references.[6][1][4]

### Layer 1: Climate and weather conditioning
The first layer ingests global NWP or reanalysis data to define the environmental backbone of hazard occurrence and evolution. Variables may include steering winds, sea-surface state, column moisture, instability, large-scale pressure patterns, soil moisture proxies, drought indicators, and other fields relevant to the peril under study.[4][3]

This layer is not itself the catastrophe model. Its role is to provide physically coherent conditioning information so that downstream stochastic and parametric components preserve meaningful dependence structures.[6][4]

### Layer 2: Event generation
The second layer builds stochastic event catalogs using statistical-dynamical generators that are anchored to historical observations but expanded through physically constrained perturbations. For tropical cyclone this may involve track perturbation, frequency weighting, and environmental conditioning. For other perils it may involve event resampling, copula-like dependence structures, or peril-specific stochastic generators informed by climate state variables.[8][1]

This layer must produce event sets rich enough to support tail estimation and portfolio stress testing. Pure historical replay is insufficient because the empirical sample is too short for many return-period questions, while unconstrained learned generation is insufficiently transparent for defensible tail modelling.[1][4]

### Layer 3: Primary hazard footprint construction
The third layer computes the first-order hazard footprint using the simplest physically credible model available for the relevant peril. Parametric wind models remain appropriate for cyclone wind. Reduced-form hydrologic or surge proxies may define broad flood or coastal hazard envelopes. Earthquake, where included, would use its own hazard machinery but still connect to the same exposure and vulnerability layers.[8][1]

The key methodological principle is proportionality: the modelling complexity should match the decision variable. If a portfolio analysis requires event-level loss ranking rather than street-by-street dynamic flow simulation, then a transparent reduced-form or parametric method may be preferable to an expensive full solver.[19][1]

### Layer 4: Selective ML refinement
The fourth layer applies ML only where there is a strong justification in terms of efficiency, calibration, or local refinement. The preferred model classes are, in order, generalized additive models, linear models with interactions, gradient-boosted trees, random forests, small feed-forward neural networks, and only then compact convolutional architectures for localized gridded tasks.[4]

The most appropriate tasks for this layer are residual bias correction, local downscaling, surrogate emulation of computationally expensive local hazard operators, and interpretable residual correction to vulnerability or loss ratios. These uses are consistent with the broader climate-ML literature, which shows that constrained correction and surrogate tasks are more stable and auditable than unconstrained full replacement.[17][18][16][6][4]

A critical requirement is that every ML component must have a reference baseline and an out-of-sample validation design. Complex models should only be retained if they materially outperform simpler alternatives on metrics relevant to catastrophe modelling rather than generic forecast error alone.[4]

### Layer 5: Exposure and vulnerability modelling
Exposure should be represented using an OED-compatible schema so that locations, accounts, and reinsurance structures are cleanly separated and validated. This is crucial for multi-peril modelling because a unified hazard engine is of limited value if each peril requires an incompatible portfolio representation.[5][12]

Vulnerability should begin with interpretable impact functions that link hazard intensity to damage ratio or loss ratio. These functions may vary by occupancy, construction type, protection class, geography, and secondary modifiers, but their base form should remain intelligible and auditable.[2][1]

Claims data can be used to calibrate residual adjustments, but the methodology should avoid replacing the whole vulnerability surface with an opaque black-box model unless the evidence is overwhelming. In catastrophe science, interpretability is not merely stylistic; it is part of model governance, debugging, and communication with users.[1][4]

### Layer 6: Financial loss analytics
The final layer applies deductibles, limits, attachment points, occurrence and aggregate structures, and treaty logic to event-level losses. This layer should remain downstream from hazard and ground-up loss modelling so that the same event set can be reused across multiple financial structures without regenerating the scientific hazard chain.[5][1]

This separation also improves computational efficiency and auditability. The scientific model can be validated against hazard and damage evidence, while the financial model can be validated against policy terms and aggregation logic.[1]

## Uncertainty quantification and validation
A PhD-quality catastrophe methodology must treat uncertainty as a central object of analysis, not as a reporting appendix. CLIMADA’s uncertainty and sensitivity work shows that uncertainty can be propagated through hazard, exposure, and vulnerability inputs and that the relative importance of these sources may vary substantially across contexts.[11][2]

The proposed methodology should distinguish at least five uncertainty classes: aleatory event variability, hazard-model structural uncertainty, exposure uncertainty, vulnerability uncertainty, and surrogate-model uncertainty. Where climate conditioning is included, scenario uncertainty and climate-response uncertainty should also be separated conceptually from present-climate calibration error.[2][16][3]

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

## Data governance and interoperability
A mature catastrophe platform must also be a data-governed platform. This means versioned hazard inputs, documented transformations, source provenance, reproducible stochastic catalogs, standardized exposure schemas, and explicit separation between calibration datasets and production datasets.[5][1]

This is more than good software engineering. It is a scientific requirement because catastrophe models are composite systems built from heterogeneous data sources with different spatial, temporal, and epistemic properties. Without careful governance, it becomes impossible to attribute output changes to hazard science, vulnerability updates, portfolio edits, or implementation error.[5][1]

At minimum, the GUCM should include metadata for hazard source, event-generation version, vulnerability-function version, exposure-validation status, and climate-conditioning scenario. This creates an audit trail that is essential for both research reproducibility and operational trust.[5][1]

## Why an Efficient Hybrid Modeling Architecture is the most defensible choice
The literature does not support a purely historical, purely full-physics, or purely AI-first catastrophe architecture as the best general solution. A purely historical model is limited by sample length and is increasingly strained by non-stationarity. A purely full-physics chain is often too computationally expensive and too operationally inflexible for repeated stochastic loss analysis across multiple portfolios and scenarios. A purely AI-driven model is difficult to govern, difficult to explain, and vulnerable to extrapolation failure under changing hazard distributions.[19][3][4][6]

The hybrid architecture is superior because it allocates each modelling family to the task it handles best. NWP and reanalysis provide physical backbone and coherent environmental dependence. Statistical-dynamical generators provide tractable tail expansion. Parametric or reduced-form physical models provide interpretable first-order footprints. ML provides targeted efficiency gains and corrections where the mapping is narrow enough to validate. Standardized exposure schemas and interpretable vulnerability functions preserve portability and governance.[5][4][1]

This is the most balanced choice scientifically because it respects physical process knowledge, observational limitation, and climate non-stationarity simultaneously. It is also the most balanced choice computationally because it avoids unnecessary high-fidelity computation without collapsing into opaque approximation.[4][6][16]

## Recommended final methodology
The most balanced and PhD-defensible methodology for the GUCM is therefore the following:

1. Adopt a modular hazard-exposure-vulnerability-financial architecture consistent with open catastrophe principles.[2][1]
2. Use global NWP and reanalysis as the environmental conditioning backbone for weather-sensitive perils.[6][4]
3. Build stochastic event catalogs with statistical-dynamical generators anchored to historical observations but expanded through physically constrained perturbation.[1]
4. Compute primary hazard footprints with the simplest physically credible parametric or reduced-form models suited to the decision variable.[19][1]
5. Apply ML only for constrained residual correction, local downscaling, or surrogate emulation of computationally expensive local operators, after strong baseline comparison.[18][16][4]
6. Represent exposure and treaty data in OED-compatible structures to ensure interoperability and repeatability.[5]
7. Use interpretable vulnerability functions as the base loss translation layer, with residual calibration where claims support it.[2][1]
8. Separate scientific loss generation from downstream financial terms so event loss tables remain reusable and auditable.[1]
9. Quantify uncertainty across hazard, exposure, vulnerability, surrogate, and climate-scenario layers rather than only at the portfolio-output stage.[11][2][3]
10. Explicitly incorporate non-stationarity and climate conditioning into the interpretation and perturbation of event sets.[7][3]
11. Institute formal surrogate-model governance, including fallback rules and out-of-support detection.[16][4]
12. Maintain full data provenance, versioning, and reproducible model lineage across all modules.[5][1]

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
- **[43]** *Understanding Cat Model Uncertainty* (Fathom). `https://www.fathom.global/insight/understanding-catastrophe-model-uncertainty/`

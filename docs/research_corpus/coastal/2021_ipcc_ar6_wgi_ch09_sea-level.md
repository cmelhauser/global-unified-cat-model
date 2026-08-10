# IPCC AR6 sea-level context for coastal hazard

## Citation and access

Fox-Kemper, B., Hewitt, H. T., Xiao, C., et al., 2021. “Ocean, Cryosphere and
Sea Level Change.” In *Climate Change 2021: The Physical Science Basis.
Contribution of Working Group I to the Sixth Assessment Report of the
Intergovernmental Panel on Climate Change*, Chapter 9. Cambridge University
Press. <https://doi.org/10.1017/9781009157896.011>. Open chapter PDF:
<https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter09.pdf>.

**Open-access status:** the IPCC chapter is openly downloadable. It is an
assessment of evidence and projections, not a primary sea-level time-series or
inundation dataset.

## Scope and evidence

- **Peril/domain:** physical drivers of ocean change and sea-level change,
  including regional and coastal context relevant to coastal inundation.
- **Spatial/temporal domain:** global and regional assessment across historical
  observations and future climate scenarios; it does not specify a GUCM-H grid
  or an event-catalogue representation.
- **Inputs discussed:** tide-gauge and satellite observations, ocean and ice
  observations, climate-model projections, and process understanding. Public
  status must be verified for any actual product selected from these families.

## Candidate public-data roles

- **Method and uncertainty evidence:** establishes that mean sea level, tides,
  surge, waves, regional processes, and uncertainty sources must be considered
  explicitly rather than treating future mean sea level as a uniform add-on.
- **Scenario context:** may inform a future scenario/conditioning decision
  after the project defines scope; it is not a primary historical-event input.
- **Independent validation:** the assessment itself is not validation data.
  Validate historical water levels/inundation with independent observations and
  test scenario implementation against the chosen source's documented
  quantities and uncertainty bounds.

## Method options supported (none selected)

1. Model historical coastal hazard as a decomposition of baseline/mean level,
   tide, and storm-driven water-level components, with a separately justified
   wave/runup treatment where within scope.
2. Treat sea-level-change scenarios as an explicit outer conditioning variable
   with documented regional values and uncertainty, not a loss assumption.
3. Limit the first coastal slice to historical extreme water level and defer
   future scenario conditioning until spatial datum, process, and validation
   decisions are accepted.
4. Exclude processes that cannot be represented and validated at the selected
   scale, documenting the resulting scope limitation.

No component set, scenario family, projection horizon, regionalisation,
probability treatment, or inundation method is selected by this card.

## Independent-validation implications

- Validate components and totals separately where observations permit: mean
  level, tide, surge/residual, and observed inundation should not be conflated.
- Future projections cannot be validated as events; validate historical
  reconstruction skill, dimensional consistency, and uncertainty propagation
  while clearly labelling forward scenarios as conditional projections.
- Hold out stations, events, coast types, and/or periods so that water-level
  validation is not merely a re-score of inputs or calibrated sites.

## Assumptions, limitations, and uncertainty

- Coastal hazard has regional relative-sea-level drivers; vertical land motion,
  datum, local ocean dynamics, and process combinations matter.
- Extreme water levels do not by themselves determine inland inundation;
  terrain, connectivity, barriers/defences, waves/runup, river interaction,
  and event timing introduce additional uncertainty.
- This model is hazard-only: scenario information must not be combined with
  population, assets, vulnerability, or protection standards to create risk or
  loss outputs.

## GUCM-H decision supported

**Coastal C-01 — define the coastal-hazard scope, component decomposition, and
future-sea-level conditioning boundary, including what processes are deferred
and how their uncertainty is reported.**

## Integration note for the corpus/data integrator

Add this as open assessment/method-context evidence, not as a primary input
row. Its cited projection products must each receive separate access and
provenance review before consideration.

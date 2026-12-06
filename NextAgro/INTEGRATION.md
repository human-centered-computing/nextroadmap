# University–farmer reference architecture (proposed)

Date: 2026-12-06 · Related: [NextAgro analysis](ANALYSIS.md).

## Responsibilities and integration

```text
Approved hardware / simulator -> NextIoT [device registry + telemetry]
                                 |       |         |
                                 v       v         v
                           NextEnergy NextWater NextVision
                                 \       |         /
                                  +---- NextAgro --+ <-> University & farmer panels
                                         ^
                                      NextGeo (authorized locations/maps)
```

NextGeo accepts authorized georeferenced vision features asynchronously; NextEnergy may consume inspection outputs and NextWater may use energy forecasts. These are optional versioned event/read contracts, not circular startup requirements. NextAI serves models via API; NextVision orchestrates image-specific pipelines while NextAgro interprets reviewed agronomic results. NextData catalogs authorized data rather than replacing the source systems; NextStorage holds permission-scoped media objects, not arbitrary private records. NextID, NextRole, NextOrg and private NextConfig govern identity, authorization and institution configuration. NextMonitor, NextLog, NextNotify and NextAudit support operations and traceability. NextVoice, NextApproval and NextTask handle cases/review/action, NextReport and NextResult measure outcomes, NextArticle supports research drafts. NextEthics/NextHuman oversee permitted use and human benefit.

## Minimal data exchange

All contracts are proposed and versioned. Observation: tenantId, siteId, sourceDeviceId, eventId, timestamp UTC, property, value, unit, quality, provenance, permitted scope. Derived results additionally include input reference, algorithm/model revision, confidence, uncertainty and review status. Consumer APIs authorize by tenant/site and purpose; producers own their records. Use idempotent asynchronous events, reference IDs and retry limits. No shared private database, no cross-tenant wildcard subscriptions, no fabricated missing values. Cameras may provide permitted media references, not continuous unrestricted video streams.

## User workspaces

**University:** campus assets, experiments, approved field-data access, assigned farmer cases and expert review. For research define a question, baseline, eligibility/sample, methods, permissions and independent reviewer; publish only approved aggregate outcomes with limitation statements.

**Farmer:** own farm data, observations (manual/lab or IoT), request advice, see source/date/provenance of actionable suggestions and official support opportunities, accept/reject suggestions and submit feedback. Sharing with university is purpose-limited and revocable subject to lawful retention; researchers cannot browse private farm records by default. No automated grant submission or guaranteed eligibility.

## Sequence

1. P0: define common contracts, six private workspaces and synthetic data for separate university/farm tenants.
2. P1: NextIoT mock feeds, NextEnergy production/consumption, NextGeo maps, NextWater mass balance, NextVision batch analysis; no physical controls.
3. P2: NextAgro two-role dashboard, manually reviewed advisory and official-source support workflow; independently test access isolation, quality, usability, resilience and benefit indicators.
4. P3: permission-reviewed campus pilot at Harran University, then consenting external farms. Establish real equipment, data rights, experts and baseline first. No public deployment, procurement or real data is authorized by this analysis.

## Safety and evaluation

AI cannot directly actuate pumps, valves or electrical equipment; approved automation needs local safety interlocks, permission and manual override. No clinical, water-safety, cadastral or engineering certification. Keep simulated vs measured vs predicted data explicit. Baseline time-to-help, energy kWh/unit, water m³/unit, yield kg/m², input costs and accessibility; compare with a pre-registered baseline and uncertainty. Check failures, inequities, privacy incidents, adverse impacts, burden and rebound. Independent evidence review before claiming benefits. This is design, not a verified pilot.

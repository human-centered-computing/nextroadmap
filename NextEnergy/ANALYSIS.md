# NextEnergy — initial product and research analysis

- Analysis ID: NENERGY-A01; revision 1; date 2026-12-06.
- Status: Proposed — new module and planning authorized; design and runtime implementation, physical control, deployment and research enrollment remain unapproved.
- Source discussion: https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-energy
- Independent product: https://github.com/human-centered-computing/nextenergy (private, initial commit `67e25c28cc127f10a3a053564ad020cb2c80e23f`, verified 2026-12-06); Framework specification: https://github.com/human-centered-computing/nextlife-framework/tree/main/NextEnergy.
- Accountable human: HCC maintainer to designate; independent technical/rights reviewer and university domain specialist to be assigned. AI-assisted drafting; no measured result or acceptance claim.

## 1. Human need and goal
A shared energy management and research service for campus buildings and farms, beginning with photovoltaic monitoring.
PV asset and meter model; generation, imports, exports, consumption, storage state; energy balance and yield; forecasts; abnormal output, maintenance and cost scenarios.

Research questions:
- Can measured inverter/meter data be reconciled with location-based PVGIS estimates, weather and uncertainty?
- Which interventions improve self-consumption and energy per useful output without shifting costs or affecting reliability?
- What evidence distinguishes dirty modules, shading, weather and equipment faults?

## 2. Verified baseline and gaps
A private initial product repository exists; no functional implementation or device integration was inspected or tested. Existing NextLife modules are design dependencies, not evidence of a deployed integration. Harran University is the intended first pilot, not an assertion of institutional permission, installed equipment or an existing study. Measure current workflow, resource use, accessibility and cost before judging benefit. Start with synthetic data; do not import identifiable farm or campus records.

## 3. Alternatives and reuse
Compare SunSpec read-only data map (when hardware supports it) with vendor or manual CSV adapters; use PVGIS for reference scenarios, compare prediction against local measured baseline and simple persistence; no vendor or model version selected.

Relevant source references (checked 2026-12-06; candidate standards/tools and project sources, not verified versions or licenses for deployment):
- [SunSpec Modbus](https://sunspec.org/modbus/)
- [SunSpec specifications](https://sunspec.org/specifications/)
- [JRC PVGIS user manual](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en)
- [NextOpenSource Core catalog](https://github.com/human-centered-computing/nextopensource/tree/main/Core): evaluate reusable upstream components before implementation; do not fork or duplicate without justification.
- [NextLife software standards](../SOFTWARE-STANDARDS.md) and [HCC engineering standards](https://github.com/human-centered-computing/.github/blob/main/ENGINEERING-STANDARDS.md). Select pinned compatible releases, validate upstream provenance, licenses, security, maintenance and costs; record ADR, version inventory, SBOM, upgrade/rollback and rejected alternatives. HCC default AGPL-3.0 software; separate rights for images, datasets and models. No third-party source is copied by this analysis.

## 4. Product and architecture
Owns energy-domain metrics and scenarios; NextIoT provides telemetry and safe command channel; NextGeo supplies site context; NextVision provides approved visual evidence; NextAI supplies optional models through API. No unapproved grid dispatch, tariff promises, battery control or electrical engineering certification.

**Domain records (proposed):** EnergySite, Asset, MeterChannel(direction, unit), EnergyInterval(start/end, kWh, measured/estimated, coverage), Forecast(modelRevision, weatherSource, interval, expectedRange), Anomaly(with evidence refs). Do not conflate power kW with energy kWh or import with export.

**Versioned contracts (proposed, not implemented):** GET /v1/sites/{id}/energy?from&to, GET /v1/sites/{id}/balance, GET /v1/sites/{id}/forecasts; energy.anomaly.v1 includes quality and linked evidence. NextIoT adapter maps verified meter/inverter registers and signs; no direct write registers.

**Design dependencies:** [NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole). These are integration references, not mandatory synchronous startup dependencies. Optional data exchange uses asynchronous versioned events or bounded read APIs to avoid circular runtime coupling.
**Consumer modules:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextWater](https://github.com/human-centered-computing/nextwater).\n
**Shared rules:** NextID identity and scoped NextRole authorization, NextOrg/NextConfig institutional settings (private), explicit tenant/site membership and device authorization, NextData catalog/provenance, NextStorage approved object references, NextNotify alerts, NextLog/NextAudit scoped evidence, NextReport and NextResult for verified outcomes. NextAI provider access is API-only; consequential advice/control requires authorized human review and local physical interlocks. No shared cross-service database. Use shared NextDesign shell, English canonical and Turkish/German/Arabic options, keyboard/mobile access, readable errors and explicit measured/simulated/estimated/missing labels. Minimize data retention and PII; support low-bandwidth and lawful data portability.

**Risks and safeguards:** Misinterpreted meter directions, gaps, tariff changes, overestimated savings, electrical hazards. Qualified engineers own physical installation and interlocks; keep export policy and tariff inputs dated and separate actual savings from projections. No automatic grid commands.

## 5. Proposed work and sequencing
P0 simulate generation/consumption/import/export; P1 dashboard, balance and anomaly review; P2 authorized campus read-only meter data and weather estimates; P3 review farmer deployment and approved scheduling.

First milestone: Synthetic PV array plus consumption meter for one campus site and one farm; read-only dashboard with kW, kWh, daily energy balance, simulated alarms and clearly labeled forecast versus measured data.

Costs and operational constraints: first collect sensor/data/model/integration and support requirements; compare existing infrastructure, open-source reuse, hosting, energy/compute/network, calibration, maintenance/training and accessibility cost. No procurement or budget commitment.

## 6. Acceptance and impact
Proposed: reconcile synthetic kWh balances within 1% rounding tolerance; flag missing meter data instead of treating it as zero; compare forecast MAE against persistence on held-out days; measure kWh/unit and savings against a verified baseline, not hypothetical revenue.
Thresholds above are proposed fixture/pilot acceptance criteria, not verified performance. Appoint independent reviewers and agree measured baseline, sample size, test splits/periods, uncertainty and harm checks before running a pilot. Publish only permitted aggregated results; distinguish hypothesis, simulated tests, observed use and independently verified benefit. Do not infer causality from an observational pilot. Document failures and rollback.

## 7. Review and decision
Decision to initialize the six independent NextLife module workspaces and discuss the above scope requested 2026-12-06. Implementation and pilots require separate human authorization and independent review. Open questions: named owners, actual device/data accessibility, domain and ethics approval, source/license compatibility, technology pins and deployment constraints. Preserve discussion history; transfer only reviewed conclusions into this analysis. NextDeveloper Analyst/NextCouncil review precedes scoped development. Main branch cross-links are canonical after coordinated PR merges.

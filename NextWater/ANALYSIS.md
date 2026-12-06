# NextWater — initial product and research analysis

- Analysis ID: NWATER-A01; revision 1; date 2026-12-06.
- Status: Proposed — new module and planning authorized; design and runtime implementation, physical control, deployment and research enrollment remain unapproved.
- Source discussion: https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-water
- Independent product: https://github.com/human-centered-computing/nextwater (private, initial commit `d628f45fb8201b758571d14c2a7be646c089cae2`, verified 2026-12-06); Framework specification: https://github.com/human-centered-computing/nextlife-framework/tree/main/NextWater.
- Accountable human: HCC maintainer to designate; independent technical/rights reviewer and university domain specialist to be assigned. AI-assisted drafting; no measured result or acceptance claim.

## 1. Human need and goal
Shared resource and water management for university sites and farms, including reservoirs, wells, irrigation and conservation.
Sources, reservoirs, meters, water level, pressure, flow and quality observations; storage balance, leak/anomaly flags, irrigation delivery schedules and pumping energy.

Research questions:
- Can flow/level measurements and a mass balance distinguish leakage from planned irrigation and sensor errors?
- What is the water and energy tradeoff of scheduling pumping with PV production while protecting availability?
- How can crop water demand and quality estimates be validated against field and laboratory evidence?

## 2. Verified baseline and gaps
A private initial product repository exists; no functional implementation or device integration was inspected or tested. Existing NextLife modules are design dependencies, not evidence of a deployed integration. Harran University is the intended first pilot, not an assertion of institutional permission, installed equipment or an existing study. Measure current workflow, resource use, accessibility and cost before judging benefit. Start with synthetic data; do not import identifiable farm or campus records.

## 3. Alternatives and reuse
Compare simple mass balance and rule-based simulated scheduling with EPANET hydraulic models and FAO CROPWAT evapotranspiration-based demand; compare remote-sensing WaPOR with local measurements. Validate model assumptions, quality-test methods and required permissions before selecting components.

Relevant source references (checked 2026-12-06; candidate standards/tools and project sources, not verified versions or licenses for deployment):
- [EPA EPANET](https://www.epa.gov/water-research/epanet)
- [FAO CROPWAT](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [FAO WaPOR](https://www.fao.org/land-water/resources/tools/databases/wapor/en)
- [NextOpenSource Core catalog](https://github.com/human-centered-computing/nextopensource/tree/main/Core): evaluate reusable upstream components before implementation; do not fork or duplicate without justification.
- [NextLife software standards](../SOFTWARE-STANDARDS.md) and [HCC engineering standards](https://github.com/human-centered-computing/.github/blob/main/ENGINEERING-STANDARDS.md). Select pinned compatible releases, validate upstream provenance, licenses, security, maintenance and costs; record ADR, version inventory, SBOM, upgrade/rollback and rejected alternatives. HCC default AGPL-3.0 software; separate rights for images, datasets and models. No third-party source is copied by this analysis.

## 4. Product and architecture
Owns water-domain assets, volume balances and delivery proposals; NextIoT owns raw signals and safe actuation, NextEnergy energy accounting, NextGeo site geometry, NextAgro crop-specific demand/agronomy. No water safety certification, direct chemical dosing, uncontrolled pump/valve action or mixing of drinking, swimming, fish and irrigation circuits.

**Domain records (proposed):** WaterSource, Reservoir(capacity, level-to-volume curve), Meter(flow/volume/pressure), QualityObservation(analyte, unit, method, measuredAt, laboratoryRef), WaterBalance(interval, inputs, withdrawals, losses, quality), Schedule(targetVolume, constraints, approval). Safety circuits modelled separately.

**Versioned contracts (proposed, not implemented):** GET /v1/water-assets, GET /v1/reservoirs/{id}/balance, POST /v1/schedules:propose, GET /v1/water-alerts; water.low_level.v1 and water.balance_anomaly.v1. NextIoT command integration disabled until reviewed; use NextEnergy forecast only as a scheduling input, respect water needs and minimum level.

**Design dependencies:** [NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole). These are integration references, not mandatory synchronous startup dependencies. Optional data exchange uses asynchronous versioned events or bounded read APIs to avoid circular runtime coupling.
**Consumer modules:** [NextAgro](https://github.com/human-centered-computing/nextagro).\n
**Shared rules:** NextID identity and scoped NextRole authorization, NextOrg/NextConfig institutional settings (private), explicit tenant/site membership and device authorization, NextData catalog/provenance, NextStorage approved object references, NextNotify alerts, NextLog/NextAudit scoped evidence, NextReport and NextResult for verified outcomes. NextAI provider access is API-only; consequential advice/control requires authorized human review and local physical interlocks. No shared cross-service database. Use shared NextDesign shell, English canonical and Turkish/German/Arabic options, keyboard/mobile access, readable errors and explicit measured/simulated/estimated/missing labels. Minimize data retention and PII; support low-bandwidth and lawful data portability.

**Risks and safeguards:** Flooding, dry-run pump, contamination, pressure failures and delayed alerts; enforce independent physical interlocks and manual controls, prevent cross-connection between water types, deny unsafe/degraded commands. Quality sensor values are not a substitute for required laboratory testing.

## 5. Proposed work and sequencing
P0 simulate tanks/meters and data gaps; P1 balance, alerts and compare pump schedules; P2 read-only approved campus supply and lab records; P3 farm delivery proposals with expert review and separately approved safe hardware control.

First milestone: Simulated well, reservoir, inflow/outflow and irrigated zones; volume balance, low-level and leak alerts; compare manual and PV-aware schedule in simulation. Sensor values tagged measured/estimated/lab-confirmed.

Costs and operational constraints: first collect sensor/data/model/integration and support requirements; compare existing infrastructure, open-source reuse, hosting, energy/compute/network, calibration, maintenance/training and accessibility cost. No procurement or budget commitment.

## 6. Acceptance and impact
Proposed: synthetic balance reconciles within 2% fixture tolerance; detect predefined leak and low-level scenarios, block commands when level/pressure missing or invalid; test local override; compare m³ and kWh/m³ with baseline without reducing delivered water or safety.
Thresholds above are proposed fixture/pilot acceptance criteria, not verified performance. Appoint independent reviewers and agree measured baseline, sample size, test splits/periods, uncertainty and harm checks before running a pilot. Publish only permitted aggregated results; distinguish hypothesis, simulated tests, observed use and independently verified benefit. Do not infer causality from an observational pilot. Document failures and rollback.

## 7. Review and decision
Decision to initialize the six independent NextLife module workspaces and discuss the above scope requested 2026-12-06. Implementation and pilots require separate human authorization and independent review. Open questions: named owners, actual device/data accessibility, domain and ethics approval, source/license compatibility, technology pins and deployment constraints. Preserve discussion history; transfer only reviewed conclusions into this analysis. NextDeveloper Analyst/NextCouncil review precedes scoped development. Main branch cross-links are canonical after coordinated PR merges.

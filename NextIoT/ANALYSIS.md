# NextIoT — initial product and research analysis

- Analysis ID: NIOT-A01; revision 1; date 2026-12-06.
- Status: Proposed — new module and planning authorized; design and runtime implementation, physical control, deployment and research enrollment remain unapproved.
- Source discussion: https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-iot
- Independent product: https://github.com/human-centered-computing/nextiot (private, initial commit `f9ddc0fd15048e0e99e84c9ec7cd4ecadde0c464`, verified 2026-12-06); Framework specification: https://github.com/human-centered-computing/nextlife-framework/tree/main/NextIoT.
- Accountable human: HCC maintainer to designate; independent technical/rights reviewer and university domain specialist to be assigned. AI-assisted drafting; no measured result or acceptance claim.

## 1. Human need and goal
Reusable device, gateway and sensor infrastructure for universities, farms and future smart environments.
Device registry; gateway enrollment; time-series observations; connectivity and health; calibration, quality and units; camera metadata; approved rules and safe actuator commands.

Research questions:
- Which open protocols and gateway designs minimize vendor lock-in and support intermittent rural connectivity?
- How do we distinguish true changes from drift, sensor failure, missing samples and duplicate or late messages?
- How can local safety interlocks, human authorization, audit and offline fallback coexist with automation?

## 2. Verified baseline and gaps
A private initial product repository exists; no functional implementation or device integration was inspected or tested. Existing NextLife modules are design dependencies, not evidence of a deployed integration. Harran University is the intended first pilot, not an assertion of institutional permission, installed equipment or an existing study. Measure current workflow, resource use, accessibility and cost before judging benefit. Start with synthetic data; do not import identifiable farm or campus records.

## 3. Alternatives and reuse
Compare a standards-based MQTT broker + thin gateway adapter against direct HTTPS and a reviewed existing IoT stack; evaluate Mosquitto as candidate, SensorThings semantic mapping for observations. Hardware expertise, gateway cost, connectivity, storage retention and certificate rotation determine adoption.

Relevant source references (checked 2026-12-06; candidate standards/tools and project sources, not verified versions or licenses for deployment):
- [OASIS MQTT 5.0](https://www.oasis-open.org/standard/mqtt-v5-0-os/)
- [Eclipse Mosquitto](https://mosquitto.org/)
- [OGC SensorThings API](https://www.ogc.org/standards/sensorthings/)
- [NextOpenSource Core catalog](https://github.com/human-centered-computing/nextopensource/tree/main/Core): evaluate reusable upstream components before implementation; do not fork or duplicate without justification.
- [NextLife software standards](../SOFTWARE-STANDARDS.md) and [HCC engineering standards](https://github.com/human-centered-computing/.github/blob/main/ENGINEERING-STANDARDS.md). Select pinned compatible releases, validate upstream provenance, licenses, security, maintenance and costs; record ADR, version inventory, SBOM, upgrade/rollback and rejected alternatives. HCC default AGPL-3.0 software; separate rights for images, datasets and models. No third-party source is copied by this analysis.

## 4. Product and architecture
Owns device identity and raw telemetry. NextIntegration handles external-system adapters; NextMonitor handles service health, not physical observations; NextData catalogs authorized streams; domain modules interpret measurements. NextVision handles image inference. No unrestricted AI-to-actuator path.

**Domain records (proposed):** Device(id, tenantId, capability, gatewayId, calibrationRef), Observation(eventId, deviceId, observedAt, receivedAt, property, numericValue, unit, quality, source), Command(id, desiredState, expiry, approval, acknowledgment). Idempotency by tenant/device/event ID; UTC event time plus original offset and clock-quality flag.

**Versioned contracts (proposed, not implemented):** Candidate read contracts: GET /v1/devices, GET /v1/observations?deviceId&from&to; POST /v1/observations via scoped gateway; event observation.recorded.v1 / device.offline.v1. Command path remains simulated initially. Validate unit/quality, stale data and broker authorization.

**Design dependencies:** [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextMonitor](https://github.com/human-centered-computing/nextmonitor) · [NextLog](https://github.com/human-centered-computing/nextlog). These are integration references, not mandatory synchronous startup dependencies. Optional data exchange uses asynchronous versioned events or bounded read APIs to avoid circular runtime coupling.
**Consumer modules:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextGeo](https://github.com/human-centered-computing/nextgeo).\n
**Shared rules:** NextID identity and scoped NextRole authorization, NextOrg/NextConfig institutional settings (private), explicit tenant/site membership and device authorization, NextData catalog/provenance, NextStorage approved object references, NextNotify alerts, NextLog/NextAudit scoped evidence, NextReport and NextResult for verified outcomes. NextAI provider access is API-only; consequential advice/control requires authorized human review and local physical interlocks. No shared cross-service database. Use shared NextDesign shell, English canonical and Turkish/German/Arabic options, keyboard/mobile access, readable errors and explicit measured/simulated/estimated/missing labels. Minimize data retention and PII; support low-bandwidth and lawful data portability.

**Risks and safeguards:** Replay/duplicate events, compromised devices, sensor drift, clock error, battery exhaustion and outages; encrypted transport and storage, per-device credentials, least privileges, rotation, local safety interlocks, manual override, and fail-safe without cloud. No firmware selection or command approval yet.

## 5. Proposed work and sequencing
P0 simulator, device registry, schema validation and tenant permissions; P1 replay/recovery, monitoring and notification; P2 evaluate supported read-only adapters on institution-approved devices; P3 safety-reviewed control (separate authorization).

First milestone: Enroll two synthetic devices in isolated campus and farm tenants, simulate temperature, soil moisture, inverter readings and outages; chart streams with unit and quality status; send one simulated alert through NextNotify. No physical commands in the first release.

Costs and operational constraints: first collect sensor/data/model/integration and support requirements; compare existing infrastructure, open-source reuse, hosting, energy/compute/network, calibration, maintenance/training and accessibility cost. No procurement or budget commitment.

## 6. Acceptance and impact
Proposed: reject every cross-tenant access and invalid unit; detect 100% of injected offline events; replay a 30-minute disconnection without duplicate persisted event IDs; document latency p50/p95, data completeness and maintenance burden. Measure farmer/operator completion time against a manual log baseline.
Thresholds above are proposed fixture/pilot acceptance criteria, not verified performance. Appoint independent reviewers and agree measured baseline, sample size, test splits/periods, uncertainty and harm checks before running a pilot. Publish only permitted aggregated results; distinguish hypothesis, simulated tests, observed use and independently verified benefit. Do not infer causality from an observational pilot. Document failures and rollback.

## 7. Review and decision
Decision to initialize the six independent NextLife module workspaces and discuss the above scope requested 2026-12-06. Implementation and pilots require separate human authorization and independent review. Open questions: named owners, actual device/data accessibility, domain and ethics approval, source/license compatibility, technology pins and deployment constraints. Preserve discussion history; transfer only reviewed conclusions into this analysis. NextDeveloper Analyst/NextCouncil review precedes scoped development. Main branch cross-links are canonical after coordinated PR merges.

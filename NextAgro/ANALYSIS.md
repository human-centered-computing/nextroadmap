# NextAgro — initial product and research analysis

- Analysis ID: NAGRO-A01; revision 1; date 2026-12-06.
- Status: Proposed — new module and planning authorized; design and runtime implementation, physical control, deployment and research enrollment remain unapproved.
- Source discussion: https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-agro
- Independent product: https://github.com/human-centered-computing/nextagro (private, initial commit `173dc6065d865119cf4b0017326523f71fcc2585`, verified 2026-12-06); Framework specification: https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAgro.
- Accountable human: HCC maintainer to designate; independent technical/rights reviewer and university domain specialist to be assigned. AI-assisted drafting; no measured result or acceptance claim.

## 1. Human need and goal
Human-centered university–farmer platform: academic knowledge and permitted field evidence support practical production and measurable benefit. Harran University is the intended first pilot, subject to institutional authorization; farmers are the subsequent external users.
University panel (research sites, reviewed advisory cases, consented datasets, experiments and outcome review); farmer panel (Farm, Soil, Water, Climate, Vision, Energy, Advisor, Support, Market, Performance); academic research and multilingual accessible mobile/offline experience.

Research questions:
- Can university-reviewed, explainable recommendations help farmers improve production and reduce avoidable water/energy/input use compared with current practice?
- How can farmers with and without sensors access equitable support, including text/voice, low connectivity and human escalation?
- How can advice, official grant eligibility sources and outcomes be traced without taking farmers' data control or misrepresenting causal evidence?

## 2. Verified baseline and gaps
A private initial product repository exists; no functional implementation or device integration was inspected or tested. Existing NextLife modules are design dependencies, not evidence of a deployed integration. Harran University is the intended first pilot, not an assertion of institutional permission, installed equipment or an existing study. Measure current workflow, resource use, accessibility and cost before judging benefit. Start with synthetic data; do not import identifiable farm or campus records.

## 3. Alternatives and reuse
Compare manual extension/advisory workflow and paper records, direct farm application and reusable NextLife domain services; evaluate FAO demand/productivity methods and official Turkish rural support portal with date validation and authorized integration. Farmer without IoT can submit a question or manual/lab observation. No duplicate generic survey, reporting, identity, AI or messaging engine.

Relevant source references (checked 2026-12-06; candidate standards/tools and project sources, not verified versions or licenses for deployment):
- [FAO WaPOR agricultural productivity](https://www.fao.org/land-water/resources/tools/databases/wapor/en)
- [FAO Crop Water Requirements](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [Türkiye Ministry of Agriculture rural development portal](https://kirsalkalkinma.tarimorman.gov.tr/)
- [NextOpenSource Core catalog](https://github.com/human-centered-computing/nextopensource/tree/main/Core): evaluate reusable upstream components before implementation; do not fork or duplicate without justification.
- [NextLife software standards](../SOFTWARE-STANDARDS.md) and [HCC engineering standards](https://github.com/human-centered-computing/.github/blob/main/ENGINEERING-STANDARDS.md). Select pinned compatible releases, validate upstream provenance, licenses, security, maintenance and costs; record ADR, version inventory, SBOM, upgrade/rollback and rejected alternatives. HCC default AGPL-3.0 software; separate rights for images, datasets and models. No third-party source is copied by this analysis.

## 4. Product and architecture
Owns agricultural context (farm/plot, crop/season, tasks, advice, support case, outcomes); consumes NextIoT, NextEnergy, NextVision, NextGeo and NextWater APIs rather than recreating them. NextAI advisory only; lab-confirmed soil analysis is distinct from sensor estimates; no automatic pesticide or fertilizer dosing, grant entitlement guarantee, application submission or sharing without authorization. University and farmer tenant records are separate; research uses explicit permitted datasets, withdrawal and minimum disclosure.

**Domain records (proposed):** Farm(tenant, operator, geoSiteRef), Plot, CropCycle, ObservationRef(domain, time, quality), AdvisoryCase(request, consentRef, evidence, recommendation, author/reviewer, followUp), SupportOpportunity(officialURL, sourcePublishedAt, checkedAt, expiry, requirementsVersion), ResearchDatasetScope(purpose, consent/approval, expiry), BenefitEvidence(baseline, outcome, adverseEffects). No duplicate identities or raw device databases.

**Versioned contracts (proposed, not implemented):** GET /v1/farms/{id}/overview, POST /v1/advisory-cases, GET /v1/support-opportunities, POST /v1/research-access-requests; agro.advice.reviewed.v1 and agro.outcome.recorded.v1. University agronomist can see assigned consented cases only; farmer controls scope and withdrawal. NextAI API generates drafts with evidence and confidence; human verifies before consequential advice.

**Design dependencies:** [NextIoT](https://github.com/human-centered-computing/nextiot) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextID](https://github.com/human-centered-computing/nextid) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextOrg](https://github.com/human-centered-computing/nextorg) · [NextVoice](https://github.com/human-centered-computing/nextvoice) · [NextApproval](https://github.com/human-centered-computing/nextapproval) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextResult](https://github.com/human-centered-computing/nextresult) · [NextArticle](https://github.com/human-centered-computing/nextarticle) · [NextEthics](https://github.com/human-centered-computing/nextethics). These are integration references, not mandatory synchronous startup dependencies. Optional data exchange uses asynchronous versioned events or bounded read APIs to avoid circular runtime coupling.

**Shared rules:** NextID identity and scoped NextRole authorization, NextOrg/NextConfig institutional settings (private), explicit tenant/site membership and device authorization, NextData catalog/provenance, NextStorage approved object references, NextNotify alerts, NextLog/NextAudit scoped evidence, NextReport and NextResult for verified outcomes. NextAI provider access is API-only; consequential advice/control requires authorized human review and local physical interlocks. No shared cross-service database. Use shared NextDesign shell, English canonical and Turkish/German/Arabic options, keyboard/mobile access, readable errors and explicit measured/simulated/estimated/missing labels. Minimize data retention and PII; support low-bandwidth and lawful data portability.

**Risks and safeguards:** Incorrect agronomic advice, inequitable access, farm-location leakage, commercial confidentiality, stale subsidy information, conflicts of interest or claimed causal results without evidence. Keep expert review, dated official sources, opt-in and revocable sharing, minimum access, anonymous/aggregated publication only after review, no refusal of service based on research participation.

## 5. Proposed work and sequencing
P0 simulator and two role-specific panels using fictional data; P1 university-owned lab/approved campus measurements and expert workflow, without external farmer records; P2 authorized limited farmer participation and evaluation; P3 scale, field evaluation and research publication only after approvals. Harran first; no actual partnership, devices or live pilot claimed.

First milestone: Synthetic Harran campus greenhouse and farmer case, authorized role-scoped panels; show soil/water/energy/vision observations with provenance; create an advisory request through NextVoice, expert review and farmer-readable recommendation, follow-up and NextResult evaluation; support portal links with source date and human review. No live devices, farmer data or grants applied.

Costs and operational constraints: first collect sensor/data/model/integration and support requirements; compare existing infrastructure, open-source reuse, hosting, energy/compute/network, calibration, maintenance/training and accessibility cost. No procurement or budget commitment.

## 6. Acceptance and impact
Proposed: farmer and university roles cannot read each other's restricted data; complete one simulated advisory case from request to independently reviewed closure; all recommendations link evidence and confidence, all grants link official dated sources. Compare time to useful response, kg/m², water m³/kg, energy kWh/kg and net input costs against pre-defined baseline with uncertainty; monitor accessibility, false alerts, unequal outcomes and burden.
Thresholds above are proposed fixture/pilot acceptance criteria, not verified performance. Appoint independent reviewers and agree measured baseline, sample size, test splits/periods, uncertainty and harm checks before running a pilot. Publish only permitted aggregated results; distinguish hypothesis, simulated tests, observed use and independently verified benefit. Do not infer causality from an observational pilot. Document failures and rollback.

## 7. Review and decision
Decision to initialize the six independent NextLife module workspaces and discuss the above scope requested 2026-12-06. Implementation and pilots require separate human authorization and independent review. Open questions: named owners, actual device/data accessibility, domain and ethics approval, source/license compatibility, technology pins and deployment constraints. Preserve discussion history; transfer only reviewed conclusions into this analysis. NextDeveloper Analyst/NextCouncil review precedes scoped development. Main branch cross-links are canonical after coordinated PR merges.

## Coordinated reference architecture
See [university–farmer module roles, contracts and sequence](INTEGRATION.md).

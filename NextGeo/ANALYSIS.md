# NextGeo — initial product and research analysis

- Analysis ID: NGEO-A01; revision 1; date 2026-12-06.
- Status: Proposed — new module and planning authorized; design and runtime implementation, physical control, deployment and research enrollment remain unapproved.
- Source discussion: https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-geo
- Independent product: https://github.com/human-centered-computing/nextgeo (private, initial commit `b40dc4385913c540290f018269d1a0916926e818`, verified 2026-12-06); Framework specification: https://github.com/human-centered-computing/nextlife-framework/tree/main/NextGeo.
- Accountable human: HCC maintainer to designate; independent technical/rights reviewer and university domain specialist to be assigned. AI-assisted drafting; no measured result or acceptance claim.

## 1. Human need and goal
Shared geographic information and spatial analysis for campus, farms and later urban applications.
Sites and parcels; coordinate reference systems; map layers; terrain/elevation/slope; satellite and drone georeferencing; hazard-screening overlays; map permissions and provenance.

Research questions:
- How accurately can licensed DEM, surveyed ground points and imagery characterize slope and spatial risk?
- Which coordinate transformations and metadata preserve traceability and avoid false precision?
- How can sensitive parcel and infrastructure maps remain private while aggregate maps support research?

## 2. Verified baseline and gaps
A private initial product repository exists; no functional implementation or device integration was inspected or tested. Existing NextLife modules are design dependencies, not evidence of a deployed integration. Harran University is the intended first pilot, not an assertion of institutional permission, installed equipment or an existing study. Measure current workflow, resource use, accessibility and cost before judging benefit. Start with synthetic data; do not import identifiable farm or campus records.

## 3. Alternatives and reuse
Evaluate PostGIS spatial extension and OGC Features vs existing GIS integrations/read-only layers and simple GeoJSON for MVP. Verify PostgreSQL compatibility/extension maintenance, basemap rights, DEM accuracy, storage cost and update responsibility. TKGM is a human reference; no scraping or implied cadastral API permission.

Relevant source references (checked 2026-12-06; candidate standards/tools and project sources, not verified versions or licenses for deployment):
- [OGC API Features](https://www.ogc.org/standards/ogcapi-features/)
- [PostGIS](https://postgis.net/)
- [TKGM Parsel Sorgu](https://parselsorgu.tkgm.gov.tr/)
- [NextOpenSource Core catalog](https://github.com/human-centered-computing/nextopensource/tree/main/Core): evaluate reusable upstream components before implementation; do not fork or duplicate without justification.
- [NextLife software standards](../SOFTWARE-STANDARDS.md) and [HCC engineering standards](https://github.com/human-centered-computing/.github/blob/main/ENGINEERING-STANDARDS.md). Select pinned compatible releases, validate upstream provenance, licenses, security, maintenance and costs; record ADR, version inventory, SBOM, upgrade/rollback and rejected alternatives. HCC default AGPL-3.0 software; separate rights for images, datasets and models. No third-party source is copied by this analysis.

## 4. Product and architecture
Owns spatial geometries and map layer metadata, not legal title, cadastral certification or engineering hazard determinations. NextVision produces image features; NextGeo maps them. NextAgro owns farm operations; NextWater hydraulic domain; NextData catalog and rights; external cadastral layers only with permitted access.

**Domain records (proposed):** SiteGeometry(id, tenantId, CRS, geometry, source, surveyStatus), Layer(id, sourceRevision, validAt, scale/resolution, license, precision), SpatialResult(inputRefs, methodRevision, uncertainty, geometry). Store coordinate axis order and units; avoid false parcel/legal precision.

**Versioned contracts (proposed, not implemented):** GET /v1/sites/{id}/geometry, GET /v1/layers, POST /v1/spatial-jobs, GET /v1/spatial-jobs/{id}; spatial.layer.updated.v1. Evaluate OGC Features compatibility; use NextVision detections as approved georeferenced features, not raw uncontrolled camera feeds.

**Design dependencies:** [NextIoT](https://github.com/human-centered-computing/nextiot) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig). These are integration references, not mandatory synchronous startup dependencies. Optional data exchange uses asynchronous versioned events or bounded read APIs to avoid circular runtime coupling.
**Consumer modules:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro).\n
**Shared rules:** NextID identity and scoped NextRole authorization, NextOrg/NextConfig institutional settings (private), explicit tenant/site membership and device authorization, NextData catalog/provenance, NextStorage approved object references, NextNotify alerts, NextLog/NextAudit scoped evidence, NextReport and NextResult for verified outcomes. NextAI provider access is API-only; consequential advice/control requires authorized human review and local physical interlocks. No shared cross-service database. Use shared NextDesign shell, English canonical and Turkish/German/Arabic options, keyboard/mobile access, readable errors and explicit measured/simulated/estimated/missing labels. Minimize data retention and PII; support low-bandwidth and lawful data portability.

**Risks and safeguards:** Wrong CRS, stale data, low-resolution elevation models, location privacy and legal misuse. Clearly label screening, not official flood or parcel report; validate against surveys and authorized regulatory sources; publish aggregate maps only after reidentification review.

## 5. Proposed work and sequencing
P0 synthetic layer and known CRS/geometry fixtures; P1 map/slope and provenance reporting; P2 authorized campus survey and uncertainty check; P3 agricultural layer integration and screening studies with qualified specialists.

First milestone: Synthetic campus and farm polygons and sample elevation layer; map assets and permitted geometry; compute slope with source resolution/CRS, flag uncertain overlays and demonstrate access isolation. No live cadastral scraping.

Costs and operational constraints: first collect sensor/data/model/integration and support requirements; compare existing infrastructure, open-source reuse, hosting, energy/compute/network, calibration, maintenance/training and accessibility cost. No procurement or budget commitment.

## 6. Acceptance and impact
Proposed: validate 100% of geometry fixtures and CRS round trips within fixture tolerance; compare elevation/slope against an authorized survey sample; reject cross-tenant queries, label every layer with source/date/resolution/license; measure map setup time and error rates.
Thresholds above are proposed fixture/pilot acceptance criteria, not verified performance. Appoint independent reviewers and agree measured baseline, sample size, test splits/periods, uncertainty and harm checks before running a pilot. Publish only permitted aggregated results; distinguish hypothesis, simulated tests, observed use and independently verified benefit. Do not infer causality from an observational pilot. Document failures and rollback.

## 7. Review and decision
Decision to initialize the six independent NextLife module workspaces and discuss the above scope requested 2026-12-06. Implementation and pilots require separate human authorization and independent review. Open questions: named owners, actual device/data accessibility, domain and ethics approval, source/license compatibility, technology pins and deployment constraints. Preserve discussion history; transfer only reviewed conclusions into this analysis. NextDeveloper Analyst/NextCouncil review precedes scoped development. Main branch cross-links are canonical after coordinated PR merges.

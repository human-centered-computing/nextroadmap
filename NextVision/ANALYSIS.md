# NextVision — initial product and research analysis

- Analysis ID: NVISION-A01; revision 1; date 2026-12-06.
- Status: Proposed — new module and planning authorized; design and runtime implementation, physical control, deployment and research enrollment remain unapproved.
- Source discussion: https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-vision
- Independent product: https://github.com/human-centered-computing/nextvision (private, initial commit `2daa382e5400696ac5b0f70e83ac8bd5bc7dd849`, verified 2026-12-06); Framework specification: https://github.com/human-centered-computing/nextlife-framework/tree/main/NextVision.
- Accountable human: HCC maintainer to designate; independent technical/rights reviewer and university domain specialist to be assigned. AI-assisted drafting; no measured result or acceptance claim.

## 1. Human need and goal
Independent and reusable image/video processing infrastructure, not a farm-only subsystem or a duplicate of NextView.
Enhancement (RetinexTapetum), detection, segmentation, classification, tracking, video analysis (Tapetum Sentinel), OCR, dataset/model training, evaluation and versioned inference APIs.

Research questions:
- Does low-light enhancement improve downstream detection and tracking rather than just visual appearance?
- How do models generalize between laboratory, greenhouse, campus, seasonal light and drone images without data leakage?
- What are the accuracy, latency, compute, privacy and false-alarm tradeoffs for edge versus centralized inference?

## 2. Verified baseline and gaps
A private initial product repository exists; no functional implementation or device integration was inspected or tested. Existing NextLife modules are design dependencies, not evidence of a deployed integration. Harran University is the intended first pilot, not an assertion of institutional permission, installed equipment or an existing study. Measure current workflow, resource use, accessibility and cost before judging benefit. Start with synthetic data; do not import identifiable farm or campus records.

## 3. Alternatives and reuse
Compare original-image inference, classical enhancement and reviewed RetinexTapetum adapter; compare standalone detection/tracking and Tapetum Sentinel workflow. Evaluate OpenCV and task-model licensing, dataset permissions and GPU/edge costs; retain upstream version/attribution, do not rebrand/copy proprietary models.

Relevant source references (checked 2026-12-06; candidate standards/tools and project sources, not verified versions or licenses for deployment):
- [RetinexTapetum / tapetum-framework](https://github.com/human-centered-computing/tapetum-framework)
- [Tapetum Sentinel](https://github.com/human-centered-computing/tapetum-sentinel)
- [OpenCV](https://opencv.org/about/)
- [NextOpenSource Core catalog](https://github.com/human-centered-computing/nextopensource/tree/main/Core): evaluate reusable upstream components before implementation; do not fork or duplicate without justification.
- [NextLife software standards](../SOFTWARE-STANDARDS.md) and [HCC engineering standards](https://github.com/human-centered-computing/.github/blob/main/ENGINEERING-STANDARDS.md). Select pinned compatible releases, validate upstream provenance, licenses, security, maintenance and costs; record ADR, version inventory, SBOM, upgrade/rollback and rejected alternatives. HCC default AGPL-3.0 software; separate rights for images, datasets and models. No third-party source is copied by this analysis.

## 4. Product and architecture
Owns visual jobs, model/pipeline version and spatial outputs. NextAI is the provider/model-access layer via API; NextIoT handles camera/device metadata and intake; NextStorage authorized media; NextGeo georeferencing; consuming modules own operational interpretations. Preserve Tapetum projects' independent identities, history and licenses; reuse only reviewed adapters. No biometric surveillance or unreviewed health/disease diagnosis.

**Domain records (proposed):** MediaRef(tenant, authorized asset URI, license, retainedUntil), VisionJob(taskType, mediaRef, pipelineRevision, modelRevision, parameterHash, state), Detection(class, confidence, bounds, timestamp), EvaluationRun(dataSplitHash, metric, computeProfile, reviewer). Keep original independent of derivative and log provenance.

**Versioned contracts (proposed, not implemented):** POST /v1/vision/jobs, GET /v1/vision/jobs/{id}, GET /v1/vision/jobs/{id}/results; vision.result.v1 contains scoped storage refs, uncertainty and model version. NextAI model access is API-only; NextVision may execute reviewed task-specific runners behind stable interfaces.

**Design dependencies:** [NextIoT](https://github.com/human-centered-computing/nextiot) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextEthics](https://github.com/human-centered-computing/nextethics) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextNotify](https://github.com/human-centered-computing/nextnotify). These are integration references, not mandatory synchronous startup dependencies. Optional data exchange uses asynchronous versioned events or bounded read APIs to avoid circular runtime coupling.
**Consumer modules:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextGeo](https://github.com/human-centered-computing/nextgeo).\n
**Shared rules:** NextID identity and scoped NextRole authorization, NextOrg/NextConfig institutional settings (private), explicit tenant/site membership and device authorization, NextData catalog/provenance, NextStorage approved object references, NextNotify alerts, NextLog/NextAudit scoped evidence, NextReport and NextResult for verified outcomes. NextAI provider access is API-only; consequential advice/control requires authorized human review and local physical interlocks. No shared cross-service database. Use shared NextDesign shell, English canonical and Turkish/German/Arabic options, keyboard/mobile access, readable errors and explicit measured/simulated/estimated/missing labels. Minimize data retention and PII; support low-bandwidth and lawful data portability.

**Risks and safeguards:** False positives/negatives, domain shift, privacy leakage, unsafe conclusions, copyrighted or sensitive media. Never overwrite originals; shorten retention, restrict camera field and avoid personal identification; require human review of consequential predictions and reversible model release.

## 5. Proposed work and sequencing
P0 batch job and permissions using synthetic/licensed inputs; P1 compare enhancement versus no enhancement on same holdout; P2 low-light video/edge benchmark and human-reviewed agricultural/energy scenes; P3 authorized domain deployment with thresholds chosen by validation.

First milestone: A reproducible synthetic or licensed-image job: raw vs enhanced images, object detection, optional tracking; API job status, model and threshold metadata, reviewed labels, visually verifiable outputs. Batch first; video/edge later.

Costs and operational constraints: first collect sensor/data/model/integration and support requirements; compare existing infrastructure, open-source reuse, hosting, energy/compute/network, calibration, maintenance/training and accessibility cost. No procurement or budget commitment.

## 6. Acceptance and impact
Proposed: same held-out split across baseline and enhancement; PSNR/SSIM/LPIPS where ground truth exists; mAP, precision/recall, false alarms, tracking IDF1 where applicable, p95 latency and resource per image; no cross-tenant media access. Report confidence and failure cases; no claimed gain without measurements.
Thresholds above are proposed fixture/pilot acceptance criteria, not verified performance. Appoint independent reviewers and agree measured baseline, sample size, test splits/periods, uncertainty and harm checks before running a pilot. Publish only permitted aggregated results; distinguish hypothesis, simulated tests, observed use and independently verified benefit. Do not infer causality from an observational pilot. Document failures and rollback.

## 7. Review and decision
Decision to initialize the six independent NextLife module workspaces and discuss the above scope requested 2026-12-06. Implementation and pilots require separate human authorization and independent review. Open questions: named owners, actual device/data accessibility, domain and ethics approval, source/license compatibility, technology pins and deployment constraints. Preserve discussion history; transfer only reviewed conclusions into this analysis. NextDeveloper Analyst/NextCouncil review precedes scoped development. Main branch cross-links are canonical after coordinated PR merges.

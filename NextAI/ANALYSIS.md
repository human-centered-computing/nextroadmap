# NextAI — current state and future analysis

- Plan ID: NAI-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAI) · [Personal Core](https://github.com/muratdelen/NextAI-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextAI) · [Existing roadmap](README.md) · [open-webui/open-webui](https://github.com/open-webui/open-webui) · [spring-projects/spring-ai](https://github.com/spring-projects/spring-ai) · [ollama/ollama](https://github.com/ollama/ollama)

## What and why
Provider-neutral AI services, human oversight and local inference. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Core derived from Open WebUI; upstream v0.6.6+ has branding restrictions. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Spring AI (Apache-2.0) for Java adapter; Ollama (MIT runtime, individual models separately licensed); Open WebUI as non-rebranded optional interface only if compliant. https://docs.openwebui.com/license/
- **HCC-specific work:** Own product-specific UI, permission and data-policy gates, provider capability and budget contracts, uncertainty, human interruption; no vendor lock-in.
- **Dependencies:** NextID, NextRole, NextAudit, NextDeveloper. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Two adapters with same contract; prevent unauthorized data egress; human can reject; measure task quality, time and error rates. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

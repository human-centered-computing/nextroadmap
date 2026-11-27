# NextLog — current state and future analysis

- Plan ID: NLOG-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextLog) · [Personal Core](https://github.com/muratdelen/NextLog-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextLog) · [Existing roadmap](README.md) · [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) · [grafana/loki](https://github.com/grafana/loki)

## What and why
Operational and security event collection. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Existing private native Spring Boot/PostgreSQL Core pinned in framework; dev security defaults need review. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Reuse reviewed NextLog-Core; OpenTelemetry and Loki for operational telemetry, not authoritative decision records.
- **HCC-specific work:** Redaction, restricted append-only audit/event interfaces, incident workflow; distinguish operational logs from NextAudit verification.
- **Dependencies:** NextID, NextRole, NextMonitor, NextAudit. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Reject unauthenticated API use; test sensitive-data masking, replay and retention; measure diagnosis time. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

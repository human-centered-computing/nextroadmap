# NextIntegration — current state and future analysis

- Plan ID: NINT-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P1 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextIntegration) · [Personal Core](https://github.com/muratdelen/NextIntegration-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextIntegration) · [Existing roadmap](README.md) · [apache/camel](https://github.com/apache/camel)

## What and why
Interoperability and external connectors. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Core placeholder; no selected license. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Apache Camel (Apache-2.0) with Java/Spring; compare native OpenAPI/event adapters for simple cases.
- **HCC-specific work:** Provider-neutral contracts, idempotency, scoped credentials, mapping, error recovery and provenance.
- **Dependencies:** NextID, NextRole, NextLog. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Contract tests and duplicate/replay failure cases; measure integration effort and synchronization errors. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

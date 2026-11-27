# NextMonitor — current state and future analysis

- Plan ID: NMON-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P1 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextMonitor) · [Personal Core](https://github.com/muratdelen/NextMonitor-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextMonitor) · [Existing roadmap](README.md) · [prometheus/prometheus](https://github.com/prometheus/prometheus) · [grafana/alloy](https://github.com/grafana/alloy) · [grafana/grafana](https://github.com/grafana/grafana) · [grafana/loki](https://github.com/grafana/loki) · [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) · [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma)

## What and why
Service health, observability and incident visibility. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Core configures Prometheus, Grafana, Loki, Promtail, OpenTelemetry Collector and Uptime Kuma. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Keep reviewed components; replace EOL Promtail with Alloy or OpenTelemetry Collector. https://grafana.com/docs/alloy/latest/set-up/migrate/from-promtail/
- **HCC-specific work:** Service-specific SLOs, alerts, redaction, change monitoring and recovery reports.
- **Dependencies:** NextLog, NextIntegration. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Simulated outage detected, logs/metrics traceable without sensitive data; measure detection/recovery time and alert burden. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

# NextMonitor — foundation plan

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Plan ID:** NMON-01  
**Status:** Proposed / deferred — planning only.  
**Design reference:** [Existing NextMonitor workspace](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextMonitor).

## What and why
Monitor service reliability, errors, resource use and operational continuity, without equating uptime with actual human outcomes.

## Planned work (not started)
1. Define service health, availability, latency, error, backlog, dependency and resource indicators plus proposed service objectives; review thresholds with humans.
2. Plan access-controlled non-sensitive metrics, alerts, incident triage, escalation, recovery and rollback; monitor local and GitHub dependency outages.
3. Record limits and costs; relate technical status to NextResult separately, not to employee performance scoring.

## Prerequisites and acceptance
Human authorization, responsible owner, approved scope, dependency and privacy review, independent reviewer, and synthetic test data.
- Synthetic failure produces an actionable alert and controlled degraded mode; test recovery, missing telemetry and false alarms.
- No sensitive values in notifications, no production access or charges; actual thresholds and reliability claims require target tests.

## Result and next step
Existing architecture documentation reviewed. No code, service, configuration, access grant, deployment or actual acceptance test is authorized or claimed here. Link future implementation and evidence to this plan. See [foundation sequencing](../NextLife-Framework/README.md).

## NMON-02 — Independent modules and central operations (2026-12-07)

Decision approved in discussion: every module must be independently deployable, startable, stoppable and testable. Inter-module communication uses authenticated, versioned APIs; no cross-module database access. NextMonitor is a control plane, not a runtime dependency or API gateway. Peer failures may degrade dependent features but must not cascade.

- Define a module manifest (ID, instance, version, environment, owner, dependencies, API endpoints and lifecycle capabilities). Proposed HTTP standards: OpenAPI, /health/live, /health/ready, protected /metrics; timeouts, bounded retries and circuit breakers.
- Dashboard: desired/observed lifecycle state, last observation, uptime, API availability, latency, errors, dependency graph, CPU/RAM/disk/network, container state, version, deployment and test evidence. Missing telemetry means unknown; observe containers even if applications are stopped.
- Authorized start/stop/restart via a separate least-privilege runtime adapter (Docker initially proposed), scoped NextID/NextRole or approved equivalent, confirmation of disruptive operations, operation ID, audit and actual-state verification. No unrestricted Docker socket in the UI or unapproved automatic restart. Fail closed on missing required authorization/audit.
- Integrate NextLog correlation, NextNotify alerts and NextAudit/NextLedger records via APIs where available; optional integrations do not block normal operation.

Acceptance: independently start/test each module and API contracts; stop a peer and verify controlled degradation; stop NextMonitor and verify modules/API calls continue; restart and reconcile stale/missing telemetry; test authorized lifecycle actions, unauthorized rejection, timeouts, adapter failure, recovery, privacy and audit in synthetic environments. Record test evidence.

Sequence: manifest/API standard, standalone and contract tests, read-only monitoring, secured lifecycle operations. Planning only; existing NMON-01 safeguards remain. No implementation or production authorization.

## NMON-03 — One-click community module activation

An admitted catalog module is listed as inactive. Download and installation begin only on an authorized **Activate** action. See [NextLife initial installation and community modules](../NextLife-Framework/DEPLOYMENT-AND-EXTENSIONS.md) for the baseline installation and activation acceptance criteria.

# NextMonitor — Preliminary Analysis Report

**Status:** proposed monitoring scope, role model and first checks. See [main analysis](ANALYSIS.md) and [NextRole](../NextRole/ANALYSIS.md). The [independent NextMonitor product baseline](https://github.com/human-centered-computing/nextmonitor/commit/5df040728885338de89bba29a59a42e8b94b082e) documents a scaffold. This report does not establish live monitoring or verified integration.

## 1. Purpose and baseline

Give operators an accurate view of current service health and user impact, with useful notifications and independently reviewable records. Monitor services within the authorized institution and environment, not employees' activity. Start from known endpoints and reviewed tooling; verify the exact dependencies, versions, permissions and deployment evidence before selecting anything.

## 2. What NextMonitor answers

| Question | Proposed observation or boundary |
| --- | --- |
| Is it reachable and ready? | Distinguish liveness, readiness, required dependencies, degraded, unavailable and unknown/stale signals. A green endpoint alone does not prove a complete user journey works. |
| Is operation intentionally paused? | Show planned maintenance independently of observed health. The scoped Module Operator changes availability; NextMonitor observes and never assumes a module can self-reopen. |
| What needs attention? | Use approved thresholds for error rates, response time, queues, storage/database and relevant dependencies. Group repeated signals and send actionable alerts to the assigned responder through NextNotify. |
| What happened and how was it resolved? | NextLog preserves correlated actions/history; NextTask tracks assigned remediation; NextAudit can verify evidence. End alert only when adopted recovery criteria are observed, not merely when a notice is read. |

## 3. Proposed roles

| Role | Scope and permissions |
| --- | --- |
| **Monitoring Viewer** | Read permitted dashboards and safe health details for assigned institution/environment/modules. No changes or unrestricted raw telemetry. |
| **Monitoring Responder** | Read assigned alerts, acknowledge, add investigation notes and escalate/route incidents under approved policy. Does not change thresholds, silence alerts globally or restart/reopen services through this role. |
| **Monitoring Policy Administrator** | Maintain approved checks, thresholds, routing and scoped maintenance silences. Production policy changes and high-impact suppressions follow authorized review. Does not gain Module Operator rights or raw personal-data access. |
| **Service Owner** | Accountable for service objectives, routing contacts, thresholds and remedial follow-up; a business responsibility, not automatic technical privileges. |
| **Module Operator** | Existing separate NextRole role for authorized activation and maintenance transitions only. Receives readiness evidence; monitoring cannot stand in for their decision. |
| **Independent Auditor** | Review purpose-scoped evidence and changes under existing NextAudit authority, without altering monitoring or operational data. A scoped collector workload is a service identity, not a human role. |

## 4. First scope and decisions pending

Begin with an authorized non-production smoke plan covering reachability, one essential dependency and one permitted synthetic user journey. Define service owner, response route, metric baseline, observation window, thresholds, suppression limits, retention and independent review before rollout. Test an actual outage, stale data, repeated alerts, planned maintenance, recovered health without automatic reopening, and cross-institution access denial. Measure detection and recovery time, repeat/noisy alerts and user downtime; technical uptime alone is not verified human benefit. No monitoring, notification, role assignment or deployment is performed by this report.

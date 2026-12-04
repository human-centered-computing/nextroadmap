# NextLife — analysis gaps and first decisions

Date: 2026-12-04. Design only. The founder confirmed configurable monitoring/notification preferences, immediate critical alerts, and visibility into the handoff from NextMonitor to NextNotify. The thresholds, roles, fallback routes and first-use scenarios below are proposals for independent review, not new production permissions or implementation authorization.

## 1. NextMonitor → NextNotify

**Ownership.** NextMonitor owns the incident, severity, affected module and evidence; NextNotify owns recipient resolution under policy, dispatch, channel delivery and read state. NextConfig holds versioned institution defaults (non-secret settings and secret references); NextRole authorizes institution/environment/service-level edits. The scoped Module Operator still decides whether to reopen a service. Neither recovery nor recipient acknowledgment alone authorizes reopening.

| Severity | Starting proposal | Handling |
|---|---|---|
| Critical | A trusted signal confirms widespread inability to sign in, an essential service interruption, or a critical incident referred by the authorized security team. Lack of data alone does not prove outage. | Dispatch immediately upon classification, without digest/quiet-hour delay, using the institution's authorized duty route. Start with module owner by default; institutions may route first to their technical/on-call team. |
| High | Essential journey degraded for multiple users or the error threshold repeatedly exceeded, but service remains available. | Configurable window, channel and escalation; batch repetitive symptoms. |
| Normal / informational | Single-user failure without systemic evidence, nonessential degradation or planned status event. | Use recipient settings; individual issues may belong in NextSupport. |
| Unknown | Metrics are stale, absent or unverifiable. | Display unknown; flag monitoring loss separately and escalate if its own scope/window qualifies. |

The proposed three-consecutive-check rule is a tunable starting point for ordinary availability, not a delay for corroborated critical incidents. Authorized administrators can configure scope, thresholds, evaluation and recovery windows, deduplication, maintenance windows and time-bounded escalation. Personal preferences configure channels, quiet hours and digest/off where policy permits; do not broadcast critical incidents to all users or bypass authorization. A confirmed unexpected critical incident should not silently disappear under a blanket maintenance rule; distinguish expected maintenance noise from newly confirmed impact. Require reason, scope, expiry and an audit trail for maintenance suppression.

**Handoff.** Use a versioned incident event with institution/environment, opaque incident ID, module key, severity, transition, occurred time, safe summary, protected reference, routing policy version and idempotency key. Persist before sending. Authenticate producer and validate scope server-side; recheck recipient access at delivery. Do not include private tokens, customer data or raw diagnostics in alerts. Retry unavailable transports with bounded backoff; do not block monitoring. Group duplicates by incident/transition/audience, not just module name. On a severity increase or verified recovery emit a new transition; preserve history. If a critical alert has no verified delivery or responder acknowledgment by its configured window, escalate to the institution's approved fallback; never escalate to an unapproved external destination.

| NextMonitor display | Meaning |
|---|---|
| Queued / retry pending | Not yet durably accepted by NextNotify. |
| Accepted by NextNotify | Handoff accepted; not evidence someone received it. |
| Delivered / delivery unverified | Show per channel only when the channel confirms it; lack of a receipt is not success. |
| Failed / suppressed | Show safe reason and, when relevant, next retry or escalation. |
| Acknowledged | Separate human responder action; not the same as delivered, read or resolved. |

**Pilot and acceptance.** Start in a disposable environment with one synthetic essential-journey failure and approved test recipients; verify immediate critical dispatch, duty fallback when primary delivery is unavailable, next notification on recovery, no repeated alert on replay, correct quiet-hours behavior for noncritical alerts, safe maintenance suppression, scoped permission denial and isolation across institutions. Start with a measured delay from critical classification to durable acceptance and first delivery attempt, and track duplicate alerts, missed alerts and time to acknowledgment. Confirm exact time budgets, fallback channel and review ownership before rollout. No live test was executed for this analysis.

## 2. NextProject — candidate decision and budget changes

**Candidate decision.** Propose an institution-appointed decision owner, distinct from the reviewer who prepared the candidate where practical. Reviewer recommends create, link to a confirmed in-scope project, request more evidence or decline with reason; authorized decision owner records disposition and safe explanation. Use NextApproval only when the institution requires formal sign-off. Return a permitted status/reason to NextVoice; do not expose private reviewer notes or close the originating feedback automatically. Changes to approved scope require review, not automatic expansion because new similar feedback arrives.

**Budget and change control.** Distinguish estimate, approved baseline, approved amendments and financial-system actuals. NextProject holds the approved work/budget reference and decision history; the finance system remains authoritative for postings. A scoped project manager requests a change with cost, schedule, scope and expected benefit effects. A separately authorized budget approver handles material changes within delegated thresholds; proposed routine corrections that do not affect approved amounts or obligations can be recorded without a new spending decision. NextApproval records where formal sign-off is required. Preserve old revisions, rejection reasons, and permissions; no spending authority flows from being project manager or Orchestrator. Threshold bands and appeal authority are institution decisions still to confirm.

**Acceptance (proposed).** Test an analyst without approval rights, one duplicated candidate, one rejected scope expansion, an approval tied to the exact amendment revision and a budget report that distinguishes actuals from estimates. Preserve NextProject support for software and non-software work; only software packages are sent to NextDeveloper.

## 3. First useful slice for the preliminary modules

| Module | Human need and proposed first scenario | Alternative, boundary and evidence |
|---|---|---|
| NextArchive | An authorized records officer can archive and retrieve a closed project's final approved decision and materials with their version and provenance. | Reuse NextDocs/NextStorage and compare metadata-only retention controls with more extensive reuse; Archive owns retention/holds, not working files or storage. Acceptance: authorized retrieval and restore, denied unauthorized access, preservation of integrity and a hold blocking disposition. No automated permanent deletion in this first slice; confirm policy, owner and recovery evidence. |
| NextKnowledge | A staff member finds a current, approved answer to a recurring question and opens the exact source; an editor can flag outdated material. | Start with curated content sourced from NextDocs and permission-aware NextSearch, compare with links-only reuse. NextKnowledge owns curated entries/review state, not the source document or search service. AI is optional, never fills gaps as fact. Acceptance: source/version visible, stale entries marked, restricted text neither indexed into public results nor returned; measure time to reliable answer. |
| NextMessage | An authorized institution project team can send and reply in one scoped discussion tied to its project and find the history. | Compare use of an existing institutional messaging tool with adapting a reviewed Core and native alternatives. NextMessage owns conversations, NextNotify only delivery of notices; consult NextEthics before any wider sharing and NextArchive for approved retention needs. Acceptance: no cross-institution access, revoked membership cannot reopen messages, reply reaches intended team, accessible interaction; no external recipients or file uploads in the first slice. |

Suggested next review: first approve the critical-incident definitions and duty fallback, then settle NextProject candidate/budget authority. Evaluate these three proposed module slices separately if their need is confirmed. Use NextAgora for unresolved cross-module governance questions and link verified decisions back here. These proposals do not assert that any module is complete or that an integration has shipped.

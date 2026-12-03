# NextNotify — current state and future analysis

- Plan ID: NNOT-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P2 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextNotify) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextNotify)

## What and why
Consent-aware notifications and reminders. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Personal workspace reference; no separate Core found. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Native Spring event/outbox and approved email/push or NextMessage adapters; avoid a new broker until needed.
- **HCC-specific work:** Preferences, priority, deduplication, delivery status and opt-out; no unsolicited monitoring.
- **Dependencies:** NextIntegration, NextMessage, NextID. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Retry without repeated notices; honor opt-out; measure relevant delivery and notification fatigue. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.


## 2026-12-03 — notification-to-source navigation and read lifecycle

- Requirement ID: NNOT-A01-R01. Source: human maintainer's instruction during NextNotify analysis on 2026-12-03.
- Status: Proposed for implementation; user-directed functional requirement recorded, independent review and implementation authorization pending. AI-assisted analysis.
- Observed baseline: [live NextNotify route](https://nextlife.harran.edu.tr/nextnotify) displayed a preparation placeholder on 2026-12-03; the shared shell showed a notifications button, but source navigation and read-state behavior were not tested. The [product repository](https://github.com/human-centered-computing/nextnotify/blob/fc7ba999da241b139dc32b07735d96897c013b53/README.md) documents a scaffold rather than migrated implementation.

### Required behavior

- Every actionable notification must identify its source module and precise authorized target record (for example a NextVoice feedback item, NextApproval request or NextTask assignment), not merely a module homepage. Resolve the target using a validated internal route or approved deep-link contract.
- Selecting the notification from the header bell, inbox or supported external channel opens that target. The source module must confirm successful authorized loading; only then mark the particular recipient's notification as read (record `read_at` idempotently). Clicking alone, a failed request, missing target, authentication redirect or access denial must not silently clear the unread notification.
- After successful read-state persistence, immediately remove the notification from unread views and decrement the shared unread badge; synchronize other open views/sessions with server truth. Retain it in authorized notification history according to retention policy; do not delete the notification or mark the source task itself completed. Other recipients' states remain unchanged.
- If a target is unavailable or access is revoked, display a safe explanation without disclosing protected content; provide a separately explicit dismissal option where allowed. Recheck source authorization on every navigation; never grant access through a notification.
- The source owns its records and action state; NextNotify owns per-recipient read/dismissed status. Use NextID and NextRole for identity/authorization and NextOrg scope where applicable. Record minimal audit metadata in NextLog, without copying sensitive source content.

### Acceptance tests (proposed; not executed)

| ID | Scenario | Expected result |
|---|---|---|
| R01-T1 | Select a notification with an authorized existing target | Exact record opens; selected item leaves unread list and count decreases by one; remains in history. |
| R01-T2 | Target fails to load or user lacks access | No read transition, no protected data disclosure, clear error. |
| R01-T3 | Repeated clicks, concurrent sessions or retry | Idempotent read transition; count never decrements twice and all views converge. |
| R01-T4 | Two recipients of the same event | Opening by one recipient does not alter the other's unread state. |
| R01-T5 | User opens a notification for a pending approval/task | Notification becomes read; underlying approval/task remains pending until separately completed. |
| R01-T6 | Keyboard activation and screen reader | Destination is reachable and updated unread state is announced accessibly. |

Expected human benefit: less time searching for the relevant item and fewer stale notifications; measure successful target-open rate, navigation time, unread-count consistency and mistaken clearing during a permission-reviewed or synthetic pilot. No runtime validation, code change, release, or demonstrated human benefit is claimed by this analysis.

# NextVoiceResponse — unit representative resolution support

Date: 2026-12-01. Status: implemented and verified in local Docker; independent review/public production pending.

The human requested Center-appointed unit representatives supporting the resolution center, and proposed NextVoiceResponse. This is a workspace within the NextVoice domain, sharing its persistence and API, not a new identity-admin service.

| Workspace | Responsibility | Access |
|---|---|---|
| NextVoice | Create feedback and track own cases | Verified NextID owner |
| NextVoiceCenter | Manage representatives, reply, forward, resolve | Exact Center operation plus view and institution scope |
| NextVoiceResponse | View assigned unit cases and propose remedies to Center | Active unit resource membership plus verified NextID institution scope |

Center picks an active NextOrg unit/program and an active registered NextID person. Memberships have optimistic versions, soft deactivation/reactivation and immutable administrative audit rows. The exact NextRole-declared management permission is `nextvoice.center.representatives`; permanent configured administrators receive it through institution initialization. This grants no identity-write access.

Representative access is checked per request against server-owned resource ACLs, not a stale browser flag. Deactivation removes access immediately on the next request. Cases must currently be assigned to a represented unit; reassignment removes former representatives' access. Representatives see public responses and their current unit's internal messages, not other units' internal instructions. They cannot reply to the feedback owner, reassign, manage memberships or close cases. Closure remains with Center.

Support notes use existing RESPONDED events with `audience=CENTER` and unit snapshots. Owner APIs omit these events entirely. Notes are revision/idempotency protected; resolved cases reject new notes. Earlier case history is preserved through forward migration V6. No email notification/task/project delivery is claimed.

## Executed evidence

- NextVoice `143e716f9206b6565c6e7bf6cf85b7202591c4e5`: 31 tests passed on host and Java 21 Docker (29 API/security plus 2 migrations).
- NextLife `1cc23e5f91587c75f5d98f2d9b47c14437b6557a`: 60 UI tests and production/Docker builds passed, including representative management and draft/retry behavior.
- NextConfig `check-nextvoice-response.py`: actual NextID synthetic human, scoped assignment, current-unit privacy, support replay, owner redaction, Center-only closure, reassignment, immediate revocation/reactivation and cleanup passed over verified HTTPS.
- `check-module-routing.py`: canonical shared routes/menu, legacy redirects, API protection and issuer passed.
- `check-administrator-headers.py`: enlarged 8215-byte administrator bearer still returns institution and 402 unit/routing entries.
- Existing credentials/MFA retained. Private backup taken before V6; test memberships, audit fixtures, cases/events and client cleaned without exporting production data.

45 domain modules remain; Center and Response are two workspaces, not extra domain products. Public navigation exposes a workspace entry; authenticated nonmembers receive an empty membership/case list. No real representative assignment was made because the human has not named representatives yet. Manual visual/accessibility review remains separate from automated UI and HTTPS acceptance.

NextRole live catalog verification passed: 45 domain modules and 235 declared permissions, correct grouping and disposable assign/revoke cleanup. Membership status requests require an explicit active/pasive value; omission is rejected rather than silently revoking access.

Final input-validation revision: NextVoice `2ebe3990c3a6fd437673d6f0155291d7c63b123b` requires explicit active state. The final Docker/HTTPS validation is recorded below.

Final verification: 31 tests passed again in the Java 21 Docker build; updated HTTPS representative acceptance passed including missing active-state rejection. Canonical routes, active NextVoiceResponse registry entry and full-administrator data access passed. All synthetic membership/audit/case/client fixtures were cleaned; no production representatives were changed.

## Targeted browser verification — 2026-12-01

After the human reported the assignment area missing, the existing authorized administrator browser showed the Center representative heading and unit selector. The registered-person search/selector/add button are conditional on unit selection. Selecting an example unit visibly exposed those controls. No person was selected or appointed, and no membership was changed. This verifies that specific administrative view, not the previously pending full visual/accessibility audit.

## Later lifecycle delivery — 2026-12-01

[Owner closure/usefulness and cross-module pilot](LIFECYCLE-IMPLEMENTATION.md) extends the earlier Center-only resolution phase: Center proposes closure, the registered owner confirms or requests review. Representative views expose only closure state, not personal ratings/comments. Earlier source/test counts above are historical; the latest execution record contains current sources and checks.

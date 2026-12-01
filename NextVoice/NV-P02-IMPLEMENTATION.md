# NV-P02 implementation record — positive feedback and institutional routing

Date: 2026-12-01, Europe/Istanbul. Status: Implemented and validated locally; independent review and production release pending. The requesting human asked to review NextVoice analysis and implement the application. The next existing delivery gate is NV-P02; response/task/project phases remain distinct. This record precedes the new implementation changes, preserves NV-A01 and records requirements and planned verification. Local development/validation follows the user's continuing authorization; independent acceptance and production release remain pending.

| ID | Required behavior | Implementation/acceptance plan |
|---|---|---|
| NV02-01 | Appreciation and thanks are selectable feedback kinds in four languages | Existing enum/migration draft plus shared form/detail translations; persist and replay both types |
| NV02-02 | Optional active unit/program selection; no selection targets the institution's central pool | NextOrg remains authoritative; configurable institution UUID/default pool; safe target name/kind snapshot |
| NV02-03 | Feedback authors need no NextOrg administration/view rights | Dedicated confidential workload with only `nextorg.routing.read`, exact institution claim, NextOrg audience and bounded token lifetime; authenticated NextVoice API exposes routing metadata |
| NV02-04 | User bearer never forwarded to directory; workload cannot manage organization or identity | Client-credentials lookup with fixed configured token URL and no redirects; no realm-management grant; test wrong scope, missing operation and reader-write denial |
| NV02-05 | Selected target cannot silently become central | Reject unavailable/inactive/nonselectable/foreign targets. Catalog/token failure blocks selected-target submission while explicit central submissions remain available |
| NV02-06 | Existing ownership, privacy and retry guarantees survive | Subject remains from verified JWT; own-only list/detail; immutable destination on replay; new intentional identical feedback gets a new UI idempotency key |
| NV02-07 | Existing records/data survive schema upgrade | Forward-only V2 migration; private pre-upgrade database backup; no edits to applied V1; old records default central; synthetic migration/persistence checks |
| NV02-08 | Form remains understandable when directory unavailable | Optional searchable selector, clear central default/error/retry, preserved selections/drafts, snapshot visible in confirmation/detail; four languages and RTL |

Implementation owners: independent NextVoice API and NextLife UI repositories; NextOrg owns authorized routing directory; NextConfig owns institutional workload/configuration and source pins. NextRoadmap records decisions/evidence only. No live human identities, feedback bodies, secrets, tokens or private backups are copied here.

Planned evidence: service/security regressions, frontend workflow tests, production/Docker builds, actual NextID client-credentials isolation and HTTPS synthetic positive-feedback/central/unit/program submission, replay, ownership and PostgreSQL checks. Fill executed results and exact source revisions after validation; do not label this phase complete from the plan alone.

## Docker verification finding and correction

The Java 21 Docker suite caught a replay difference that the host clock did not expose: the first response retained nanoseconds while the stored timestamp rounded to database microseconds. The implementation now sets creation time to microsecond precision before persistence, preserving exact replay metadata rather than weakening the test. The previous Docker build was rejected before container replacement/migration. Re-run the complete Docker suite and record the final source/result below.

## NextVoiceCenter scope clarification — later user instruction

The requesting human specified that problems will be resolved in NextVoiceCenter or assigned to the appropriate units. Add an operator workspace `/nextvoicecenter` within the NextVoice domain (not a new independent feedback repository/database). This is an authorized early NV-P03 slice: institutional queue, reasoned responses, assignment to an active NextOrg unit/program and explicit resolution. It does not create NextTask tasks, launch projects or automatically grant unit staff access.

Separate exact permissions: `nextvoice.center.view`, `.assign`, `.respond`, `.resolve`, with the configured institution scope. Viewing plus the action permission is required; portal/superadmin aliases do not silently grant these rights. Preserve the submitter's original destination and owner-only APIs. Store the current assignment and immutable, user-visible action history; actor identity comes from the verified token. Assignment/resolution/response notes must clearly be submitter-visible. Use revisions and per-action idempotency keys; reject stale/conflicting operations. A resolved case cannot be reassigned or answered without a future explicit reopening workflow. The submitter can see their own responses/assignment/status, not another person's feedback.

Add a forward-only V3 migration for `RECEIVED`, `ASSIGNED`, `RESOLVED`, current target snapshots, case revision and action events. Unit assignment is routing, not permission propagation or a NextTask integration. Extend service, scope, concurrency/idempotency, UI and real HTTPS synthetic acceptance; keep independent review and production release pending.

## Center-created on-behalf submissions

The user clarified that Center may initiate a case on behalf of an existing NextID user (not an unregistered/external person). Add `nextvoice.center.create`, requiring Center view plus institution scope. A separate read-only institution-realm workload provides bounded active-user search/validation, returning only user ID, username and display name; it must not manage identities. Validate the selected target again at creation. The authenticated operator is the immutable creator, the verified target is the owner, and `createdVia=NEXTVOICE_CENTER` is server-set. The user-visible source label is derived from that immutable value, never caller-supplied. The beneficiary sees the case in own tracking; creator/owner roles remain distinct. Bind idempotency to the actual creator and payload/beneficiary, preserve legacy self-created semantics, and retain provenance through a forward migration. No identity exports or actual user mappings go into Git.

## Backward-compatibility and case revision findings

Pre-routing self submissions used a fingerprint without the optional target separator. The upgraded self/no-target path now recognizes that historical hash on replay only; routing changes and center-created requests remain bound to their new hashes. Add a regression rejecting changed-target reuse. Center action times are monotonic at microsecond precision so every response dirties the case and advances the optimistic revision even within one clock quantum. These are compatibility/concurrency corrections, not a relaxation of ownership or idempotency.

## Executed local evidence — 2026-12-01

- NextVoice source `7c9509fcd5e04f451eb68dc42e82c76735f2f415`: Java 21 Docker `mvn verify`, 28 tests, zero failures/errors. V1 preserved; forward V2/V3/V4 migrations applied after private PostgreSQL backups. Existing records retained.
- NextLife source `dd3bcccc30bd0d7ee280a82843c4a19befb0bcbe`: 54 frontend tests and production build passed; shared portal Docker rebuilt.
- NextOrg source `7da83e59d174f0a5d9dae9d28b92ebe2a7d0905e`: 19 tests; narrow institution routing directory deployed.
- Real HTTPS acceptance (`nextconfig/scripts/check-nextvoice-routing.py`): positive kinds, central/unit/program selection without author Org privileges, inactive ancestry rejection, immutable replay/snapshots after rename/delete, other-owner denial and PostgreSQL persistence passed.
- Real HTTPS acceptance (`nextconfig/scripts/check-nextvoice-center.py`): registered synthetic beneficiary, server-set Center provenance, beneficiary tracking, creator not owner, assignment/response/resolution, owner-visible event history, idempotent replay and resolved-case guard passed. Synthetic records/events/clients cleaned; TLS checks enabled.
- `check-nextrole-catalog.py` passed 45-module/234-permission coverage, correct grouping and disposable assignment/revocation cleanup.
- `check-module-routing.py` passed canonical paths, central menu catalog, legacy redirects, protected APIs and unchanged issuer. Center is a workspace within NextVoice: 45 domain modules, 46 navigation entries, 234 declared permissions, including five exact Center operations.
- Identity reader has directly assigned `view-users` and `query-users`; Keycloak's built-in composite `view-users` includes `query-groups`. Effective read-role set is checked explicitly; no manage/impersonation role is granted. Safe API projects only ID, username and display name. Technical access remains broader than projected fields at the Keycloak boundary; protect its private secret accordingly.
- Repeated synthetic MFA logins within one TOTP interval can reject reuse. Run authentication checks sequentially in separate intervals; never disable MFA or reset the seed to pass validation.

The requesting human explicitly approved assigning the five Center operations to their existing administrator account. Live identity mappings stay private and are not source configuration exports. Fresh login is needed to receive changed roles. This is local Docker acceptance, not an independent review, manual browser/accessibility audit or public server release. NextTask/project creation, reopening and unit-staff permission propagation remain future work.

Institutional deployment/configuration and reproducible acceptance scripts: NextConfig `ff434f3d4010badfa2d3af1a267fab89ab5454f6`. Private backups/reports remain excluded from Git.

## Follow-up authorized correction — 2026-12-01

User reports the institution/program search unusable. Replace the hidden native-select-only search feedback with visible selectable matches, accent-insensitive multiword hierarchy matching, and a clear no-results state; preserve selected destinations and central default. Apply shared matching to Center assignment/on-behalf selectors. Verify actual input events and Turkish names.

User explicitly authorizes muratdelen as a permanent platform superadministrator for all modules. Maintain an explicit institution bootstrap administrator assignment and a composite of declared application permissions, refreshed when new module definitions are initialized. Do not bypass backend operation checks or grant technical realm-management/impersonation rights. Existing password/MFA stay unchanged; fresh login required.

Correction evidence: NextLife `cfe2778cda02ff198c4b4aaf8d004aae1e614624`; 55 frontend tests and production build passed, including real search-input events, Turkish unaccented multiword matching, visible destination selection and no-results behavior without losing the selected destination. Shared Center uses the same hierarchy matching and visible results. Live administrator verification confirmed all 234 declared application permissions plus the superadmin role through the institution-managed composite. Password and MFA remain intact.

Docker portal rebuild completed. Repeated institution initialization succeeded without credential resets; authenticated routing acceptance and canonical module/menu checks passed after the correction. Synthetic fixtures were cleaned.

## Verified data-load failure after broad administrator grant — 2026-12-01

The user clarified NextOrg institution data does not load. Browser inspection reproduced the empty institution selector and generic error. Gateway logs show HTTP 400 before application authorization. A disposable account with the same administrator composite reproduces the failure with an 8169-byte JWT; ordinary small-token API tests had missed this boundary. Bound request headers to 64 KiB at both Nginx hops and Java APIs; keep exact permission validation and TLS unchanged. Add full-administrator token acceptance for institution and routing data. This finding supersedes the earlier assumption that search presentation alone explained the user's issue.

Executed correction evidence: NextLife `f163e51` portal proxy plus NextConfig gateway/API limits deployed locally. `check-administrator-headers.py` reproduced HTTP 400 before the change with an 8169-byte synthetic bearer, then returned HTTP 200 for one institution, 402 hierarchy entries and 402 Voice routing entries after the change. Temporary client cleaned; Nginx configuration checks passed. Browser verification using the existing authorized administrator session visibly showed Harran Üniversitesi and “Birimler ve programlar 402”, with management controls. No database reset or new identity grant was needed.

## Center recipient clarification — 2026-12-01

User requests responsible unit preselected from the initial destination, editable by Center, with distinct direct replies to the owner versus forwarding a message to the selected unit. Prefer current assignment when already routed; otherwise preselect initial unit/program, retaining central when none. Keep historical/inactive targets visible but require a currently active selectable target before forwarding. Separate user-response and unit-message drafts. New assignment messages are UNIT-addressed; direct replies/resolutions remain SUBMITTER-addressed. Store immutable recipient metadata; owner history shows routing status and target but never the unit-only message body. Preserve historical submitter-visible messages using forward migration V5. No email delivery, new unit-staff grants or task/project creation is implied by assignment.

Recipient clarification implementation: NextVoice `84c4704f1307111b170a3daf9afb31c0a765dd3e`, NextLife `7d793ad55d956ebfb26cb79249b6c7d54e51b37c`. Host verification: 29 service/migration tests (including historical message audience preservation and owner body redaction), 56 UI tests and production build passed. Live deployment/acceptance evidence follows after the Docker gate.

Recipient update executed acceptance: Java 21 Docker gate passed all 29 tests, V5 applied successfully after private backup, shared UI rebuilt. Updated HTTPS Center checker passed UNIT-message redaction from owner history, direct response visibility, assignment/resolution/replay and synthetic cleanup. Full-administrator header check still returns one institution and 402 unit/routing entries. No real records or tokens exported.

## Unit representatives and resolution support — authorized 2026-12-01

Center manages named active NextID users as unit/program representatives. Introduce exact `nextvoice.center.representatives` permission (plus Center view/institution scope) for adding, deactivating and reactivating these memberships. Membership is a scoped NextVoice resource ACL, not a technical Keycloak administrator role; do not grant Center broad identity-write access. NextID verifies identity, NextRole declares the Center management operation, and active resource membership determines which assigned unit cases a representative may read/support. No institution-wide Center access is granted to representatives.

Representatives work inside their authenticated NextVoice workspace: own memberships, currently assigned unit cases, unit-addressed messages and internal solution notes to Center. They cannot reply as Center to the submitter, change assignment, manage representatives, or resolve cases. Author APIs remain own-only. A support note is CENTER-addressed, immutable, revision/idempotency protected and hidden from owner history. A representative sees only messages for the case's current assigned unit (and public replies), never another unit's internal notes. Revocation and reassignment take effect on the next server request. Preserve membership audit/version history and legacy case events with a forward-only migration. No email notification or task/project delivery is implied.

The human suggested NextVoiceResponse. Adopt `/nextvoiceresponse` as the representative workspace within NextVoice, alongside Center, not a new identity-admin service. Authenticated nonmembers see no case data. Center membership management requires an additional exact operation permission.

NextVoiceResponse is implemented locally; see [requirements and executed evidence](RESPONSE.md). Service 31 tests, UI 60 tests, Java 21 Docker, real registered-user representative workflow and all-permission data access passed. Migration V6 applied after a private backup. No actual representatives were selected or notified.

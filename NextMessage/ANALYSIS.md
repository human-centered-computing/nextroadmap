# NextMessage — current state and future analysis

- Plan ID: NMSG-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P2 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextMessage) · [Personal Core](https://github.com/muratdelen/NextMessage-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextMessage) · [mattermost/mattermost](https://github.com/mattermost/mattermost)

## What and why
In-platform collaboration and communication. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Core derived from Mattermost. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Mattermost community components only after exact license/edition review; preserve separate service via API.
- **HCC-specific work:** Human-centered notification/access preferences, localized UX, organization scoped conversations; no proprietary interface copy.
- **Dependencies:** NextID, NextRole, NextOrg, NextNotify. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Message only reaches authorized group; retention/recovery and accessibility checked; measure collaboration burden. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

## 2026-12-04 — First proposed project messaging scenario

See the [design decision and proposed acceptance checks](../NextLife-Framework/ANALYSIS-GAPS.md#3-first-useful-slice-for-the-preliminary-modules). This update does not authorize implementation or deployment.

## 2026-12-11 — clean-runtime readiness gate (local development evidence)

**Not activated.** The official NextMessage repository at
`28f20474131d5cf7873a3c0f1bd2f44075edc5ed` contains localized READMEs and an
AGPL-3.0 license file, not an application or Docker Compose build. In a
read-only local check, both the module and its expected health URL returned
the same HTML fallback as the portal home, despite HTTP 200. The runtime
module list did not list NextMessage. An HTTP success status, menu link, or
planned permission is not evidence of service readiness. No legacy service
was started; no message records were accessed.

### Decision to unblock a clean implementation

1. **Prefer a scoped legacy reuse candidate.** Record the exact upstream
   Mattermost edition/license and source revision, the exact derivative source revision
   and container digest, dependencies and version-specific obligations. Inventory
   the external adapter/API/configuration source and its own license. Reject
   mutable `latest` tags and unknown executable images. Establish an approved,
   reproducible HCC build or documented upstream pins before any image runs.
2. **Use a minimal native candidate only if reuse fails that review.** Propose
   it as a new design decision, not a substitute Docker health endpoint or
   claim that the legacy module is working. Provide the owner a comparison of
   organization-scoped access, accessibility, portability, maintenance and
   integration costs.
3. **Create a disposable acceptance stack for the chosen implementation.**
   Use fresh project/network names, loopback-only binding, disposable databases
   and synthetic identities, projects and messages. Never attach
   legacy volumes, connect to real organizations, or enable live SMTP,
   webhooks, and NextNotify. Start only explicitly approved pinned components.
4. **Prove the first useful workflow.** Verify structured JSON readiness with
   the app and database; sign in with the disposable test identities; verify
   explicit NextRole and organization/project membership; confirm an approved
   member sees an in-system synthetic project message while an unrelated
   account cannot see or send it. Verify read/compose states, keyboard access,
   failure labels, no outbound delivery, and fixture cleanup. Independent
   restart must not interrupt other services.
5. **Add the official portal route and menu only after the above gates.**
   A shell fallback, a configured link, or a registered permission is not a
   working module. NextMonitor should distinguish unverified service from
   known stopped or not installed. Publish test evidence and a rollback plan
   before considering any actual development deployment; do not migrate legacy
   messages or notification settings as part of this first slice.

**Current blocker:** no vetted deployable implementation and license/provenance
decision under the official HCC scope. The legacy inventory is evidence of a
historical topology, not permission to run or import its state.

# ND-P02 — project-driven factory and operational maintenance

[English](PROJECT-DRIVEN-FACTORY.md) · [Türkçe](PROJECT-DRIVEN-FACTORY.tr.md)

- Date: 2026-12-02. Status: **Proposed implementation design**, following Murat's requested workflow.
- Subject: NextDeveloper; implementation owners: NextProject, NextDeveloper, NextRoadmap,
  NextLife, NextConfig, NextLog and NextSupport, each in its existing repository.
- Human direction: Murat. Analysis preparation: AI-assisted. Independent design reviewer and
  implementation acceptance decision: not yet recorded. This document does not claim the adapters below run.
- Preserve ND-P01 and ND-01–ND-10. This supplements their intake, real-repository and operational
  delivery requirements; it does not replace completed code or silently reclassify old plans as delivered.

## 1. Need, beneficiaries and intended result

A person creates a project in NextProject and describes the problem once. NextDeveloper imports
that project, lets the person select the intended module/repository and authorized execution
settings, runs the twelve role stages with Orchestrator coordination before specialist analysis, records analysis under the real
project ID in NextRoadmap, produces changes in the actual target product repository, validates
an isolated local Docker deployment and its NextLife integration, then reports exact evidence.
After delivery, NextLog defects and NextSupport reports feed the same project's maintenance cycle.

Beneficiaries are project owners, developers, support staff, institutional operators and end users.
Expected benefit: less repeated entry, manual coordination and lost diagnostic context. Human
benefit is currently a hypothesis; neither generated code nor a successful build verifies it.
Non-goals: a second project system, a second incident/ticket database, automatic production changes,
AI human-approval impersonation, personal productivity rankings or a framework-only scaffold
represented as a completed module.

## 2. Current source evidence and material gaps

| Component | Observed baseline | Gap for this workflow |
|---|---|---|
| NextProject | Authenticated project list/detail and creation; title, problem, baseline, expected benefit, status, linked feedback. | NextDeveloper selector/import, stable exported revision/digest, factory handoff and approval state are absent. Current creation requires a verified NextVoice feedback ID; general manual/incident/support intake needs a typed extension. |
| NextDeveloper | Java task/role core, persistent workflow/outbox, natural-language TaskSpec, AI providers, bounded correction loop and review evidence. | `projectId` is supplied manually; no live NextProject binding. Twelve roles exist as contracts, not a proven twelve-stage production pipeline. |
| NextRoadmap adapter | `MockNextRoadmapAdapter` returns reference examples. | No live GitHub analysis write or project-ID file publication. |
| Product workspace | `IsolatedGitWorkspaceWorker` generates a multi-file bundle in temporary Git. | Its baseline is synthetic; it does not check out or prove changes against the requested target repository SHA. |
| NextLog | Real incident/audit APIs and outgoing NextDeveloper audit forwarding. | Incident-to-factory intake, approved routing and lifecycle acknowledgement are not implemented by that forwarder. |
| NextSupport | Persistent tickets, comments, SLA, NextLog source links and an outbox; all 47 module choices plus Other configured. | No verified delivery from support outbox into a development workflow. Priority/assignment events alone do not cover all relevant creation, comment and state events. |
| Docker / NextLife | Existing independent product deployments, shared OIDC shell and module registry are working local patterns. | A factory-created module has not demonstrated automatic safe provisioning, exact-artifact deployment and authenticated integration acceptance end to end. |

Exact source evidence:

- [NextDeveloper main merge e4530ac](https://github.com/human-centered-computing/nextdeveloper/commit/e4530ac7c858b529a21e0641c721c06b447ec57e), including
  [TaskSpec](https://github.com/human-centered-computing/nextdeveloper/blob/e4530ac7c858b529a21e0641c721c06b447ec57e/core/src/main/java/org/hcc/nextdeveloper/core/model/TaskSpec.java),
  [roles](https://github.com/human-centered-computing/nextdeveloper/blob/e4530ac7c858b529a21e0641c721c06b447ec57e/core/src/main/java/org/hcc/nextdeveloper/core/model/Role.java),
  [mock roadmap adapter](https://github.com/human-centered-computing/nextdeveloper/blob/e4530ac7c858b529a21e0641c721c06b447ec57e/service/src/main/java/org/hcc/nextdeveloper/service/contracts/MockNextRoadmapAdapter.java)
  and [worker](https://github.com/human-centered-computing/nextdeveloper/blob/e4530ac7c858b529a21e0641c721c06b447ec57e/service/src/main/java/org/hcc/nextdeveloper/service/worker/IsolatedGitWorkspaceWorker.java).
- [NextProject source c2d1bd0](https://github.com/human-centered-computing/nextproject/blob/c2d1bd042175e9dc1edcd9ecfbbeffbd1b3c9a80/backend/src/main/java/org/hcc/nextproject/ProjectApi.java).
- [NextSupport catalog change](https://github.com/human-centered-computing/nextconfig/pull/9);
  existing NextSupport `service/server.py` and NextLog controller contracts were inspected locally.
- Existing [role/workspace mapping](ROLE-WORKSPACES.md), [Analyst contract](ANALYST-INTEGRATION.md),
  [factory-first decision](FACTORY-FIRST-PLAN.md) and [delivery readiness](DELIVERY-READINESS.md).

Earlier local tests of these modules are evidence of their existing behavior, not acceptance of
this proposed cross-module pipeline. No real NextProject ID or target product was selected in this
request; no fictional project-ID analysis file, repository or completed factory run is created here.

## 3. Intake and the natural-language need

The NextDeveloper start screen should first offer authorized NextProject projects, with searchable
title, stable project ID and state. Selecting a project retrieves server-authorized detail; a list
row is insufficient. The “State your need in natural language” / “İhtiyacınızı Doğal Dille Belirtin”
field is populated from that detail, not from a hardcoded example or a typed foreign project ID.

| NextProject field | Factory use |
|---|---|
| `id` | Immutable `projectId`; same value in all role artifacts, tickets/incident links and audit events. |
| `title` | Display title; never a filesystem path or repository authorization. |
| `problem` | Primary `naturalLanguageNeed` input. |
| `baseline` | Observed current situation; preserve “unknown” rather than inventing a baseline. |
| `expected_benefit` | Purpose/benefit hypothesis, labelled expected. It is not observed benefit. |
| `feedbackLinks` | Restricted evidence references; do not copy raw personal reports into Git or prompts. |
| Source revision/digest | Required new handoff metadata: immutable server-issued export version and content digest. |

The imported statement is read-only as source evidence. An optional scoped clarification is stored
separately, with actor and rationale; editing it does not silently overwrite NextProject. Project
changes invalidate stale scope/analysis decisions until explicitly reconciled. No project, missing
permission or unavailable source disables start and explains the reason; it does not enable a mock fallback.

Selections: new module vs existing-product change; existing module ownership; target organization/
repository and branch policy; approved source revision; execution profile/providers; accountable
human; classification; budget/retry/time limits; acceptance criteria and local deployment profile.
The service verifies every selection and records the approved scope. UI selection grants no new privilege.

## 4. Twelve role stages, beginning with analysis

The concurrently merged founder-approved system sequence in [the consolidated analysis](ANALYSIS.md)
remains authoritative: **ORCHESTRATOR is role 1 and coordinates throughout; ANALYST is the first
specialist at stage 2.** “Begin with analysis” does not move coordination behind architecture/design.
This supplement preserves that order. Roles are responsibilities, not twelve model brands.

| Order | Canonical role | Required output / exit check | Workspace |
|---|---|---|---|
| 1 | ORCHESTRATOR | Authorized project/context, target application, scope, actor assignments and initial dependency plan; dispatch Analyst. | NextDeveloper |
| 2 | ANALYST | Evidence-based need, combined source/operator report, alternatives, scoped acceptance and project-ID analysis PR. | NextRoadmap |
| 3 | HUMAN_CENTERED_TRANSFORMATION_ARCHITECT | Affected people, rights/accessibility, benefits/harms and outcome criteria. Submit exact report to independent authorized NextCouncil review; approval advances, correction returns, rejection stops. | Existing HCTA workspace; NextCouncil gate assisted by NextHuman |
| 4 | OPEN_SOURCE_SPECIALIST | Reuse/no-build alternatives, source/license/maintenance evidence and constraints before architecture. | NextOpenSource |
| 5 | ARCHITECT | Architecture, data/API contracts, boundaries, ADRs and real target repository binding. | NextArchitecture |
| 6 | UX_UI_DESIGNER | User flow, original module UI within the NextLife shell, four languages/RTL and applicable concept decision. | NextDesign |
| 7 | DEVELOPER | Real target-checkout changes on a scoped branch from exact authorized analysis, reuse, architecture and design revisions. | Target product repository; NextDeveloper/NextCode references |
| 8 | TEST_SPECIALIST | Independent acceptance/regression checks, authorized NextLog/NextSupport evidence, reproducible outputs and failure evidence. | NextSecurity references; trusted test runner |
| 9 | SECURITY_SPECIALIST | Threat/privacy/license/dependency/secret checks of exact artifacts; findings and remediation. | NextSecurity |
| 10 | AUDITOR | Independent traceability review of source, analysis, tests, attribution and unresolved findings. | NextAudit |
| 11 | DEVOPS | Reproducible candidate image/Compose, migrations, authorized isolated local validation, monitoring and rollback evidence; prepare exact release for human decision. | NextDevOps; institution changes in NextConfig |
| 12 | HUMAN_APPROVER | Authenticated human decision bound to source, analysis and deployment-readiness evidence. Valid approval permits Orchestrator to dispatch only the authorized deployment to DevOps. | NextApproval decision reference / current human-gate contract |

NextCouncil is a governance gate inside stage 3, not a thirteenth role. NextHuman assists the
independent assessment and cannot decide for the human Council. Missing required Council/approval
readiness blocks progression; no mock success or silent waiver of a required human decision.
**Across every applicable stage**, NextContribution records distinct human/AI effort, outputs,
provenance, corrections and evidence; NextLedger anchors eligible minimized revision commitments.
These are continuous services, not stages after Human Approver. Pending ledger outbox entries
remain visible during outages; pending delivery cannot be relabelled as a committed proof.
NextResult later measures human outcomes independently.

Stages advance in this order. A failing stage returns to the responsible earlier stage and records
a new attempt; changed artifacts invalidate affected downstream checks. Each stage is persisted
before proceeding. Retry limits produce CHANGES_REQUESTED or BLOCKED, never silent skipping.
A role judged unnecessary must have a recorded scoped waiver; its absence is not a passing result.
Authors cannot independently verify their own output. A different model alone does not establish
independence. NextHuman remains a separate oversight service, not a renaming of the HCTA worker.

Approved reversible local work can run under an existing explicit scope; do not ask the requester
for each routine command. Human-only decisions remain human; new material scope, access, cost or
production-release authority cannot be invented. A merged analysis is not itself implementation approval.

## 5. Canonical analysis filename and revision

Use the **actual NextProject UUID as the Markdown filename** within the existing canonical module
workspace: `<CanonicalModule>/<projectId>.md`. For a NextDeveloper project this is
`NextDeveloper/<projectId>.md`; a new product uses its reviewed canonical module directory.
Keep existing `ANALYSIS.md` as the module overview. An index maps project ID to its one canonical
analysis path; do not create duplicate top-level projects or use a title as a path.

This is an explicit project-ID-file convention extending the earlier directory-based Analyst
contract. Specialist workspaces may retain project-ID directories, linking the exact canonical file.
Only validated UUIDs and allowlisted canonical directories are accepted; reject traversal, case aliases
and arbitrary paths. No real project file is instantiated until an authorized project is selected.

Required metadata: project/institution ID, source project revision/digest, analysis ID/version,
need/clarification references, target repository ID and source SHA, classification, scope, affected
people, twelve stage artifact links, measurable criteria, risks/unknowns, reviewer/decision state,
AI assistance and exact evidence revisions. Use restricted references rather than personal reports.

The broker writes a project-scoped branch/PR in `human-centered-computing/nextroadmap`, using the
expected previous blob/commit SHA. Concurrent edits fail with conflict; retry first rereads/reconciles.
Idempotency key: institution + project ID + source version + request ID. A GitHub outage leaves
ANALYSIS_PUBLISH_PENDING; implementation cannot pretend a local file is a reviewed canonical record.
Downstream work is bound to an exact authorized analysis commit, not a moving `main` URL.

## 6. Real target product and coding structure

The “Target Product Repository” is an independently owned repository, not NextRoadmap and not
an unverified URL returned by a model. Verify repository ID, organization, ownership, classification,
write scope, branch and exact base SHA on the server. Reuse existing source and migrations.
For a genuinely new module, an approved provisioner creates the repository/initial commit first;
only then freeze a real source SHA. Do not substitute the synthetic temporary baseline.

Architecture chooses a suitable maintainable product structure. Reuse established Java/Spring,
Angular shell and product Docker patterns where appropriate; do not force all products into one
language or duplicate identity/support/observability databases. Include implementation, meaningful
tests, migration strategy, Docker/Compose, health, English documentation plus Turkish/German/Arabic
support, runtime configuration and source attribution. Planning-only scaffolds are labelled as such.

Producer workers receive a credential-free checkout, not GitHub main/release credentials or a
Docker socket. A trusted broker publishes the candidate commit/PR and supplies trusted checks.
Untrusted generated code runs in a disposable constrained runner. Publisher, verifier and deployment
identities are distinct. Changed source or analysis SHA invalidates approval and image evidence.

## 7. Local Docker and NextLife acceptance

DevOps builds an image from the exact candidate commit, records its digest and migration version,
starts an isolated loopback-only candidate with existing data volumes preserved, and verifies:

1. Build, relevant lint/test suites, migration and readiness; failures are explicit.
2. Normal login/MFA and existing-session SSO; exact API audience/issuer/roles and denied unauthenticated access.
3. Shared UI, institution branding, English default, Turkish/German/Arabic, keyboard operation and RTL.
4. The real project-defined user task persists and reloads after restart, with contributor identities retained.
5. NextConfig source pins, gateway route, module catalog and actual API health; a UI shell's health alone is insufficient.
6. NextLog receives an authorized correlated audit event; sensitive data/keys do not enter logs or Git.
7. The module's “Report a software error” link opens NextSupport with that module selected; no ticket is submitted automatically.
8. Approved NextContribution evidence is delivered with its distinct credential; chain commitment is not authorship/benefit proof.
9. Rollback restores the previous image/configuration without dropping source rows or validator state.

Do not announce integrated delivery until these checks pass against the deployed image. Failed
candidate health must not replace a healthy existing module or enable a dead registry entry.
Production deployment and independent human-benefit verification are separate decisions.

## 8. NextLog and NextSupport as maintenance intake

New-module and maintenance work share the same project/repository binding, analysis and role gates.
A defect does not authorize arbitrary code execution or bypass review.

| Source | Trusted intake | Factory behavior | Acknowledgement |
|---|---|---|---|
| NextProject | Authorized selected project/export revision. | NEW_MODULE or CHANGE_REQUEST. | Project links analysis, run, product PR, deployed revision and decision state. |
| NextLog | Incident ID, fingerprint, module/environment, severity, version, trace/correlation refs. | Map to existing module/project/repository; create a deduplicated MAINTENANCE_PROPOSED item. Missing mapping goes to triage. | Link run/fix PR/tests; resolve only after exact-fix deployment and verification. |
| NextSupport | Authorized software-error ticket and approved development relevance; ticket ID/version and module. | Triage support-vs-code issue, link/create authorized project, then the same twelve-role development path. | Post an understandable progress/result reference; no auto-close solely because code was generated. |

The right-panel report action carries only an allowlisted module identifier and report intent.
NextSupport selects the matching service and TECHNICAL_INCIDENT after its catalog loads. Invalid
modules do not become new service codes. Include reproduction steps, expected/observed behavior,
version and optional authorized NextLog reference; never capture page tokens, form content or
private query strings. Existing drafts are preserved. Reporting alone does not authorize a code change.

The existing NextLog→NextSupport source link/fingerprint must be reused: a linked incident and
ticket are **one remediation**, not two factory runs. Store `origin`, source ID/version, project ID,
module ID, repository ID, correlation/causation IDs and a unique maintenance key. Versioned events,
transactional producer outboxes and an idempotent consumer inbox prevent duplicate starts.
Support comments are classified/redacted before provider use; internal notes retain their access policy.

Producer contracts need explicit ticket-created/updated/relevant-comment events in addition to
existing priority/assignment events. Authenticate issuers/audiences/signatures or dedicated scoped
integration credentials; do not trust a browser or an arbitrary webhook payload. Mark factory
origin and causation so its own audit/progress messages do not recursively start another repair.
Use bounded retries/dead-letter review; a high-severity label is not authority for automatic production writes.

## 9. Persistence, recovery and permissions

Keep NextProject as project source, NextRoadmap as analysis source, product Git as code source,
NextLog as operational evidence and NextSupport as ticket/SLA source. NextDeveloper stores only
workflow state and versioned references/snapshots it needs for reproducibility.

Required records: `project_binding`, `analysis_publication`, `role_stage_run`, `artifact_ref`,
`source_event_inbox`, `maintenance_link`, `delivery_evidence`, `human_decision` and existing outbox.
Use optimistic versions plus per-project/run locks. Restart resumes a completed checkpoint without
reissuing a ticket, PR, approval or deployment; cancellation revokes outstanding scoped grants.
An unavailable required service produces a visible pending/blocked state, never synthetic success.

Verify institution/project membership at every read and mutation. Role, project scope, classification,
actor separation, allowed repository/path, budget and expiry are independently enforced. Planning
must include client-scoped role tokens, bounded HTTP headers and no broad default administrator grants.
Repository content, logs and support text are untrusted inputs, not permission instructions for agents.

## 10. Delivery backlog and acceptance

| Priority / increment | Work | Observable acceptance |
|---|---|---|
| P0 / PD-01 | NextProject typed origins + versioned export; selector and need import. | Authorized project populates the exact source need. Cross-institution, stale, missing-project and forged-ID cases fail. |
| P0 / PD-02 | Project-ID analysis GitHub broker and canonical index. | A real selected project's one filename is created/updated by PR; duplicate/replayed requests do not duplicate files; stale writes conflict. |
| P0 / PD-03 | Twelve persisted role stages, the HCTA/Council gate, continuous contribution evidence and invalidation. | Recorded stage 1 is ORCHESTRATOR and stage 2 ANALYST; all twelve roles produce required evidence. Failure, restart, cancellation and self-review negatives pass. |
| P0 / PD-04 | Actual target checkout and controlled publisher. | Candidate is a diff against verified source SHA; existing files/history survive. Unknown repo, changed SHA, traversal and prohibited push are denied. |
| P1 / PD-05 | Trusted build/test and local deployment broker. | Exact image starts safely and passes the authenticated NextLife acceptance above; failed migrations/health roll back. |
| P1 / PD-06 | NextLog/NextSupport development inbox. | A linked incident/ticket causes one scoped change run; repeated/forged/stale/self-origin events do not trigger extra runs. Acknowledgement follows verified fix evidence. |
| P1 / PD-07 | Traceable contribution and operator status. | Human/AI segments, roles, source/analysis/code/image revisions, budgets and unresolved findings are inspectable without personal scores. |

Minimum synthetic walkthroughs before claiming delivery: (A) authorized project→analysis→real
candidate product→Docker→NextLife with required decisions; (B) one NextLog-linked NextSupport error→single verified repair;
(C) failure/restart/replay/cross-project/stale-approval cases. Each needs reproducible evidence and
an independent verifier. Current tests of existing modules do not pass these new scenarios by implication.

## 11. Reuse, cost and impact assessment

Prefer extending existing NextProject/TaskSpec/outbox and Java pipeline contracts to a competing
workflow store. Retain the durable SQL workflow first; evaluate Temporal separately only if real
long-running recovery/coordination measurements justify the extra operations. Reuse the current
Git provider and isolated-workspace seams, replacing their mock/synthetic behavior explicitly.
No upstream migration, new provider purchase or licensing opinion is implied by this design.

Measure repeated need-entry count, manual handoffs, time to reproducible analysis and verified local
candidate, retry/escalation rate, escaped defects, rollback success and provider/resource cost.
Baseline values are not yet measured. Proposed thresholds: one source statement per selected
project; zero duplicate runs for replayed linked events; zero cross-project reads/writes; exact
revision linkage for every accepted artifact; all declared acceptance checks passing. Outcome
benefit remains expected until observed with beneficiaries; independent verification is separate.

Open decisions: accountable implementation owner and independent reviewers; first actual project
and target repository; retention/classification policy; qualified role assignments and accepted
reuse alternatives; approved execution/network profile; event transport and failure budgets.
None requires inventing a project ID or presenting a planning document as implemented software.

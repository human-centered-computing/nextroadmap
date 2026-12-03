# NextLife — module responsibilities and integration boundary analysis

[English](MODULE-RESPONSIBILITIES.md) · [Türkçe](MODULE-RESPONSIBILITIES.tr.md)

- Analysis ID: NLF-A02 — 2026-11-30. Supplement to [NLF-A01](ANALYSIS.md), not a replacement for prior project analyses or decisions.
- **Status:** Proposed system-wide responsibility map for review. No implementation, operational data access, source migration, service activation, new authority, budget or release authorized.
- Scope: 35 verified independent product repositories in the Framework catalog; nine related HCC foundation/governance/specialist workspaces; 51 organization repositories total. The remaining seven repositories are Framework, .github governance, Human-Centered Review Council, Human-Centered Universe, Tapetum Framework, Tapetum Sentinel and PII Shield; they are not 7 additional NextLife application modules.
- Evidence snapshot: [Framework catalog at a63026e](https://github.com/human-centered-computing/nextlife-framework/blob/a63026e06d61367a2a2a37b6b8f2f9d75186ef79/README.md) and [NextRoadmap at 3e8e66e](https://github.com/human-centered-computing/nextroadmap/tree/3e8e66e200840879cbbf8b2b483d87cefac3c200); 35 Framework module READMEs, 33 catalog-module analysis records, nine supporting product READMEs and their analysis records, the NextHumanAI analysis and Council documentation were read. No production runtime verification. Existing product README and local migration records report statuses; no fresh test was run.
- Accountability: HCC human maintainer; individual source/product owners, affected-person representatives and independent reviewer(s) to be identified prior to implementation. AI-assisted synthesis, source references preserved. English canonical; Turkish translation.

## Design principles

Each product owns its domain state, contracts, code, release and authorization enforcement. Share identity, reusable connectors, storage, execution engines and audit interfaces where justified, not everyone's database. Configuration belongs to private NextConfig; upstream adaptation to NextOpenSource. English is canonical with German, Turkish and Arabic user-facing localization requirements. Use source-linked, permission-aware APIs/events; optional peer availability must not make unrelated modules unable to start. Operational coupling, exact storage technology, APIs, deployment and implementation details require reviewed ADRs, least privilege and separate approval.

## Identity, institutional structure and user access

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextLife](https://github.com/human-centered-computing/nextlife) | Personalized portal and application shell; module discovery, navigation, account context and accessible shared experience. | Does not own modules' business data or centralize all backends. |
| [NextID](https://github.com/human-centered-computing/nextid) | Authenticate people and workloads; stable identity, SSO, account/session lifecycle, technical users/groups and approved mappings. | No independent institutional authorization policy or consolidated personal dossier. |
| [NextRole](https://github.com/human-centered-computing/nextrole) | Define assignable roles, scoped permissions, delegations, approval, expiry and revocation; authorization decisions. | Does not duplicate identity or organizational hierarchy. Enforce permissions in every product. |
| [NextOrg](https://github.com/human-centered-computing/nextorg) | Institution/unit/department hierarchy and institutional membership/relationship history. | Institutional structure is not login groups or permission grants; map to approved technical groups. |
| [NextPerson](https://github.com/human-centered-computing/next-person) | All person-related information brought together in a unified, permission-aware view from authorized institutional, module and service sources; self-access, provenance and correction. | No duplicate identity, passwords or uncontrolled universal personal database; source remains authoritative. |

## Data, knowledge and documents

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextIntegration](https://github.com/human-centered-computing/nextintegration) | Reusable versioned source connectors, API/adapter contracts, mapping, secure transport and exchange. | Not the owner of scheduled collection, business records or source permissions. |
| [NextCollect](https://github.com/human-centered-computing/nextcollect) | Scheduled authorized retrieval, snapshots/incremental jobs, checkpoints, validation, deduplication, retry and run provenance. | Uses connectors and approved storage; does not create a second generic workflow engine or human form service. |
| [NextForm](https://github.com/human-centered-computing/nextform) | Versioned multilingual forms, field validation and structured submissions with permission and consent. | Does not own feedback, vote semantics or scheduled polling. |
| [NextData](https://github.com/human-centered-computing/nextdata) | Structured data access, schemas, ownership, metadata, classifications, lineage, data quality and governed datasets. | Not an unrestricted warehouse for every product; original business truth stays with owning modules. |
| [NextStorage](https://github.com/human-centered-computing/nextstorage) | Secure object/file storage, versioned content references, encryption, access, backup and restore. | No document collaboration, record disposition or business meaning ownership. |
| [NextDocs](https://github.com/human-centered-computing/nextdocs) | Documents, collaborative editing, OCR where appropriate, document versions, metadata and workflows. | Uses NextStorage for bytes and NextArchive for long-term policy; approval remains NextApproval. |
| [NextArchive](https://github.com/human-centered-computing/nextarchive) | Record retention, preservation, legal hold, controlled retrieval, lawful disposition and preservation evidence. | Does not replace active documents or backups; no automatic destructive action without policy and authorization. |
| [NextSearch](https://github.com/human-centered-computing/nextsearch) | Permission-filtered cross-module indexing, discovery, result links, source permission and deletion propagation. | Index is derived and rebuildable, never authoritative business data or a way around access rules. |
| [NextKnowledge](https://github.com/human-centered-computing/nextknowledge) | Curated, versioned and cited institutional knowledge, procedures, FAQs and guidance, with correction lifecycle. | Does not turn raw search results or AI answers into approved knowledge without review. |

## Work, communication and service delivery

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextTask](https://github.com/human-centered-computing/nexttask) | Operational work item assignment, priority, deadline, status and completion evidence. | Not a structural project portfolio or an approval decision. |
| [NextProject](https://github.com/human-centered-computing/nextproject) | Authorized structural transformation project lifecycle: objectives, milestones, resources, risks, ownership and outcomes. | Not raw feedback intake or day-to-day task queue; execution does not prove benefit. |
| [NextFlow](https://github.com/human-centered-computing/nextflow) | Versioned process definitions, triggers, orchestration, business state transitions, failure/compensation and human pauses. | Requests and waits for approvals; cannot approve. Reuse a shared compatible engine instead of competing engines. |
| [NextApproval](https://github.com/human-centered-computing/nextapproval) | Scope/revision-bound human approval, reject/defer/correction, delegation and reasoned approval history. | Does not execute work or replace Council review; AI cannot authorize consequential decisions. |
| [NextSupport](https://github.com/human-centered-computing/nextsupport) | Technical/operational support tickets, user assistance, incident routing, resolution and service-level history. | Not the general participation/impact intake. Link existing case IDs to Voice/Task rather than duplicate. |
| [NextMessage](https://github.com/human-centered-computing/nextmessage) | Permission-aware human conversations and in-platform messaging. | Not system-generated notification delivery or authoritative decision record. |
| [NextNotify](https://github.com/human-centered-computing/nextnotify) | Event-triggered notification routing, delivery status, deduplication, channel/priority and preferences. | No conversational inbox ownership; source module owns the event and business truth. |

## Human participation, research and measured outcomes

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextVoice](https://github.com/human-centered-computing/nextvoice) | Individual feedback: problems, suggestions, objections and baseline/follow-up experience data. Record three separate impact assessments: reasoned response, task when necessary, project when structurally justified. | Not collective polling, routine support ownership or automatic project creation; record reasons even if no task/project. |
| [NextVote](https://github.com/human-centered-computing/nextvote) | Defined-group consultation/surveys and eligible decision or voting processes with distinct modes and privacy. | Not all surveys are binding votes; never infer consent, authority or human benefit merely from votes. |
| [NextResult](https://github.com/human-centered-computing/nextresult) | Compare baseline and follow-up evidence, outcomes, benefit distribution, rights, harms and uncertainty; independently reviewed anonymized publication where lawful. | Does not simply equate activity, completion, popularity or expected benefit with verified outcomes. |
| [NextAgora](https://github.com/human-centered-computing/nextagora) | Ideas, reasoned discussions, research, article drafts, thought experiments and proposals; HCU stories return questions for research. | Fiction and proposals are neither empirical proof nor approved projects. |
| [NextContribution](https://github.com/human-centered-computing/nextcontribution) | Evidence-linked attribution and recognition of human effort, contribution and human benefit; distinguish actual contributors, uploaders, AI assistance and evidence. Benefit evidence from NextResult. | No automatic ranking of people, no unjustified single score or treating a ledger as proof of truth. |

## AI, presentation, observability and audit

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextAI](https://github.com/human-centered-computing/nextai) | Provider-neutral model access, model routing, prompts, permissions, budget/context controls, responsible human-in-loop AI capabilities shared by modules. | Not human-benefit verdict, human approver or sole owner of product-specific business logic. |
| [NextHuman](https://github.com/human-centered-computing/nexthuman) | Independent human-centered AI review/guidance; evidence, dignity, agency, rights, harms, uncertainty and escalation. NextHumanAI specialist research relationship remains proposed. | No duplicate model gateway, person scoring, human votes, signatures or final consequential authority. |
| [NextView](https://github.com/human-centered-computing/nextview) | Reusable personalized role-aware dashboard views and accessible visual presentation. | Not authoritative datasets, scheduled collection or report/evaluation business truth. |
| [NextReport](https://github.com/human-centered-computing/nextreport) | Reproducible operational and analytical reports, versioned definitions, aggregation and export. | Report displays evidence; NextResult independently defines/verifies human impact. |
| [NextLog](https://github.com/human-centered-computing/nextlog) | Redacted access-controlled operational event/error/security log collection and investigation evidence. | Raw logs are not audited conclusions or permission to collect everything. |
| [NextMonitor](https://github.com/human-centered-computing/nextmonitor) | Service health, availability, latency, freshness, SLO, alert detection and recovery indicators. | Does not own business collection or independent audit; alerts route to NextNotify. |
| [NextAudit](https://github.com/human-centered-computing/nextaudit) | Independent, revision-specific, tamper-evident review, evidence provenance, findings, conflicts, corrections and accountability. | Does not change reviewed artifacts, self-audit, substitute for approval, or merely copy logs. |

## Software delivery and planning

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) | Human/AI/hybrid software factory; orchestrate authorized roles, delivery tasks, handoffs, evidence and escalation. | Product code remains with product repo; no own-work approval or autonomous release. |
| [NextCode](https://github.com/human-centered-computing/nextcode) | Provider-independent Git/revision/repository management; GitHub first, reviewed local continuity. | No delivery orchestrator or ownership of product source/business roadmap. |

## Supporting foundation, governance and factory specialist workspaces

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextConfig](https://github.com/human-centered-computing/nextconfig) | Private per-institution/per-module configuration and runtime secret references; generic images remain in product/Core. | No application source, credentials in published history, or production authority implied. |
| [NextRoadmap](https://github.com/human-centered-computing/nextroadmap) | Canonical per-project analysis, alternatives, requirements, evidence, risk, acceptance and proposed plan. | A plan or its merge is not implementation approval. |
| [NextHumanCenteredTransformationArchitect](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect) | Human needs, affected groups, rights, participation, non-technical/technical transformation alternatives and measurable benefit. | Does not replace technical architecture, autonomous approval or observed impact verification. |
| [NextArchitecture](https://github.com/human-centered-computing/nextarchitecture) | Technical domain/service boundaries, architecture decisions, data and interface contracts, resilience and trade-offs. | No stakeholder authority or independent security acceptance. |
| [NextDesign](https://github.com/human-centered-computing/nextdesign) | Original UX/UI, accessibility, localization, user research, prototypes and usability evidence. | Design standards do not own product runtime state or approve deployment. |
| [NextOpenSource](https://github.com/human-centered-computing/nextopensource) | Upstream/Core inventory, version pins, reusable components, licensing, provenance, maintenance and adaptation review. | No blind copying of Core, license changes without rights, or product-specific institution configuration. |
| [NextSecurity](https://github.com/human-centered-computing/nextsecurity) | Independent functional, integration, regression, performance, accessibility and cybersecurity testing; evidence and retest. | Does not approve its own work or authorize release; NextAudit reviews evidence independently. |
| [NextDevOps](https://github.com/human-centered-computing/nextdevops) | Reproducible build, CI/CD preparation, artifacts, release readiness, rollback, backup and operational continuity. | No autonomous production deployment or access; release needs separate authorization. |
| [NextCouncil](https://github.com/human-centered-computing/nextcouncil) | Governance case management, eligible independent qualified human reviewers, evidence, reasoned decisions, appeal and escalation. | Human-Centered Review Council is the human institution/rules, not an AI or application; ordinary approvals stay NextApproval. |

## Critical boundary decisions to review

| Intersection | Proposed resolution |
|---|---|
| NextID / NextOrg / NextRole / NextPerson | Some documents refer to NextRole as group-policy owner and others to groups in NextID. Make technical group identity/directory NextID, institutional membership NextOrg, approved membership-to-role mapping and authorization policy NextRole, federated person view NextPerson. Review exact group lifecycle/API with existing Keycloak deployment before deciding. |
| NextForm / NextCollect / NextIntegration / NextData | Forms collect user submissions; Collect owns periodic source jobs and run evidence; Integration supplies connectors; Data owns governed structured dataset/schema/lineage contracts; Storage owns object bytes. Original business record remains with source owner. |
| NextFlow / NextApproval / NextTask / NextProject | Flow is orchestration; Approval records binding human authorization; Task is operational work; Project is structural change. Approval engines may be shared, but decision authority cannot be duplicated; Collect may reuse scheduling/execution infrastructure while owning its semantics. |
| NextVoice / NextSupport / NextVote | Voice is individual participation and evidence; Support is operational service case; Vote is collective consultation or eligible decisions. One reference-linked intake record, route with consent and assigned owner, never silently replicate confidential records. |
| NextLog / NextMonitor / NextSecurity / NextAudit | Logs are operational events; Monitor observes service-level metrics; Security performs independent testing; Audit evaluates evidence and accountability. Independent verification and approvals cannot be fulfilled by a producer's own logs. |
| NextAI / NextHuman / NextResult / NextCouncil / NextApproval | AI provides technical capability; Human evaluates rights, evidence and human-centered risk; Result measures real outcomes; Council supports qualified human review; Approval records authorized human decisions. NextHumanAI specialist methodology relationship remains a proposal. No AI self-approval or replacing authority. |
| NextReport / NextView / NextResult | Report provides reproducible report data/output; View presents; Result verifies observed human impact. An operational KPI is not a verified impact. |
| NextDocs / NextStorage / NextArchive / NextKnowledge / NextSearch | Document lifecycle, bytes, long-term preservation, curated guidance, derived permission-filtered discovery respectively; no duplication of ownership. |
| NextRoadmap / NextArchitecture / HCTA / NextDeveloper / NextProject / NextCode | Analyst records what and why; HCTA protects human aims; architecture defines technical contracts; Project owns authorized institutional change; Developer orchestrates delivery; Code controls versions, product repos own source. Review and release gates separate. |

## Example cross-module journeys (conceptual, not deployed)

1. **Scheduled collection (NextCollect):** NextConfig holds institution-specific source reference, schedule, allowed fields, storage destination and retention policy; authorized service principal/role via NextID/NextRole; NextIntegration fetches from approved source; NextCollect validates, deduplicates and persists with source time, collection time, source/run ID, version and checkpoint through NextData/NextStorage as appropriate. Repeated job or transient failure must not duplicate records. NextLog records restricted operational events, NextMonitor tracks run freshness/failures, NextNotify routes alerts, NextAudit verifies provenance/access. NextReport/NextView consume governed datasets; NextResult uses relevant evidence as one input, not proof of causality.
2. **Human input to outcome:** NextVoice (individual feedback and baseline/follow-up) / NextVote (group survey or explicitly authorized vote) use NextForm where appropriate; NextFlow routes. For each feedback item record response, operational task and structural project assessments including no-action rationale. NextTask executes routine work; NextProject executes approved transformations; NextApproval records required human decision; NextNotify conveys status. NextResult compares baseline and follow-up plus independent institutional evidence; NextHuman supports careful evaluation, NextAudit independently verifies, NextReport/View present authorized anonymized outcomes. Return corrections to source owners and affected people.
3. **Software delivery:** HCTA + NextAgora identify needs / alternatives; NextRoadmap records plan; NextArchitecture, NextDesign and NextOpenSource produce reviewed specialist evidence; NextDeveloper assigns authorized work; NextCode controls revision and product repository keeps implementation. NextSecurity tests, NextAudit reviews evidence, NextHuman offers human-centered review and NextCouncil governs escalated cases; NextApproval records binding human decision for exact revision. NextDevOps prepares approved build/release and rollback; NextMonitor/Log observe runtime, NextContribution records attributable effort and contribution, NextResult later verifies outcomes.

## Observed status and open questions

- 51 repositories observed; 35 catalog products exist; this does not establish installed or integrated services. NextID has a public product foundation with Core pin, Compose, theme and build scripts; prior synthetic tests reported, latest revision/publication and independent verification remain pending per product README.
- Framework contains migrated NextLife application shell and NextRole, NextLog, NextSupport service implementations; their independent product roots contain README/LICENSE only at inspection. Local checks reported on 2026-11-30; transfer, dependency resolution, reproducible stand-alone verification and production acceptance remain open. NextConfig keeps institution settings separated.
- NextAgora contains copied research and discussion files; NextDeveloper has factory architecture and templates, not a running factory. NextCollect exists with four-language specification and NCOLLECT-A01; no scheduler, live source or data collection deployed. Most remaining modules are proposed documentation; implementation readiness of each must be verified separately.
- NextHumanAI is a specialist research record, not another verified independent product; clarify method versus service boundary. HCRC is a human governance institution with rules; NextCouncil is its proposed digital support, not proof of appointments or active review. Research/experimental HCC projects are outside this module responsibility analysis.
- NextLife and NextSupport have module specs but no individual NextRoadmap project directory in the observed register. Their already migrated source and product boundaries need project-specific analyses before standalone migration. Historical NLF-A01 baseline remains preserved; catalog counts and migration changed since that dated snapshot.

## Suggested sequencing (analysis priorities, no deadline or authorization)

- P0: resolve identity/groups/organization/person/role ownership (including central vs institution-specific NextID), configuration/secrets, minimal approval and security audit; make independent module lifecycle and portable API/event contracts explicit. Before test data, define privacy, authorization, provenance, retention and metrics. Inventory existing code and transfer paths, not a rewrite by default.
- P1: separate/verify the four locally migrated shell/services; design one synthetic NextCollect pilot with NextIntegration/Data and optional Storage, logs/freshness and authorized error routing. Pair NextForm/Voice/Task/Approval for a small independently reviewed feedback flow; do not require all modules or a running factory for synthetic experiments.
- P2: expand NextProject/Vote/Result, Docs/Storage/Archive/Search/Knowledge and user-facing communication, View/Report. Define human-benefit and evidence criteria from the beginning, not after software completion.
- Workstream throughout: NextDeveloper specialist roles, NextRoadmap, HCTA, architecture, design, open-source review, independent tests/audit, approval and operational readiness; NextAI and NextHuman synthetic evaluation with human fallback and no autonomous consequential authority. Defer deployment until human authorization and evidence review.

## Acceptance, missing evidence and human benefit

Every product requires a named owner, non-goals, versioned permission-aware contract, authoritative data owner, minimal information/retention, independently reviewable tests, rollback, actual upstream versions/licenses and costs, localization/accessibility and measurable user impact. Propose pilot metrics: manual minutes and reliability/freshness of data collection; time to resolve feedback and accessibility/participation; service success and errors, harm and fairness indicators; erroneous approvals, cross-tenant isolation and independent evidence retrievability. Predeclare affected population, baseline, target, measurement window, risks and constraints, protect individual records and publish only appropriately aggregated authorized results. Treat expected, observed and independently verified benefit separately; unresolved serious rights/security issues block release. No technology selection, cost estimate, deadline or implementation decision inferred from repository count. Review boundary proposals and missing product plans with accountable human before ADRs or development.

## NLF-A02 Supplement — NextLedger (2026-11-30)

Founder approved an independent **[NextLedger](https://github.com/human-centered-computing/nextledger)** module for tamper-evident record integrity and permissioned blockchain evidence, grouped under Security & Governance. The original 44-workspace approved snapshot above is preserved. Current catalog: 36 independent Framework products + nine related workspaces = 45, with 52 organization repositories.

| Module | Responsibility | Boundary / non-goal |
|---|---|---|
| [NextLedger](https://github.com/human-centered-computing/nextledger) | Shared cryptographic commitments, signed receipts and independently verifiable, permissioned blockchain evidence for record revisions. | Not the owner of source data, human decisions or independent audit findings; keep personal data and secrets off-chain and distinguish integrity from truth. |

[NLEDGER-A01](../NextLedger/ANALYSIS.md) records the preferred Fabric pilot direction, privacy-preserving off-chain design and independent-verification requirements; no production chain is established.

## 2026-12-01 routing and local pilot update

See [NLF-A03 — canonical module routing and local delivery status](MODULE-ROUTING.md). It records later explicit authorization and tested local behavior, preserving this historical planning baseline. NextOrg institution management and the [NextVoice lifecycle/owner workspace](../NextVoice/COMPLETION.md) are locally implemented; full task/project execution and wider module/factory scope remain distinct. Development PRs and self-run tests are not independent acceptance or production release.

## NLF-A02 supplement — NextPerson (2026-12-01)

The founder reaffirmed that NextPerson is the independent module where all person-related information is brought together. See the [current NextPerson analysis](../NextPerson/ANALYSIS.md). NextID retains identity/account ownership, NextRole authorization policy, NextOrg organizational relationships and the source services authoritative domain data. All information describes the scope of the unified hub, not unrestricted storage or access. This supplement is not implementation/deployment authorization or a verified outcome.


## 2026-12-03 — clarification of software evaluation intake (NSUP-A01)

[NextSupport analysis](../NextSupport/ANALYSIS.md) now defines the proposed common intake for evaluation of **existing software** (including usefulness, usability, accessibility, preferences and improvement suggestions), alongside technical/operational support. This clarifies the earlier responsibility table without superseding NextVoice's broader participation and established outcome inputs. NextResult retains independent human-benefit assessment; use authorized, provenance-linked aggregate evidence, not duplicate raw records or ticket/ratings as proof. NextDeveloper uses relevant NextSupport evidence within existing authorized delivery gates. The dated earlier source baseline remains historical; the new analysis records observed independent service code. Implementation and runtime verification pending.


## 2026-12-03 — evaluation object boundary (NSUP-R06 / NV-A02)

NextSupport = system-use help, technical support and evaluation of existing module/feature or technical assistance. NextVoice = feedback on a human/institutional need and evaluation of the specific answer/solution received, including owner review/reopening and voluntary usefulness under NV-A02. Software errors in the NextVoice UI itself belong to NextSupport. Where both needs occur, use authorized links, no duplicate record/evidence or forced re-entry. NextResult separately labels software experience, support quality, response/solution usefulness and objectively observed outcomes; none alone proves actual benefit. [Detailed analysis](../NextSupport/ANALYSIS.md).


## 2026-12-03 — institutional service and participatory project clarification

NextVoice also provides individual information, assistance with institutional business processes (NextTask/NextFlow/authoritative service for warranted actions), formation/linkage of transformation candidates, and individual feedback on existing projects (NextProject owns project and change approvals; NextVoice owns feedback/response). Four contexts do not replace the three-impact assessment. NextSupport owns software-use help/evaluation, NextVoice assesses substantive answers/solutions, NextResult independently evaluates outcome evidence. [NV-A03](../NextVoice/INSTITUTIONAL-PARTICIPATION.md) details scope and proposed acceptance. No runtime claim.


## 2026-12-03 — outcome publication and institutional/academic access

NextResult owns measurement/evidence and verified human-benefit status; NextReport owns anonymized, approved report/dataset definitions, visualization and export delivery with scope/purpose/role and disclosure checks. NextView supplies presentation components over approved data only. Researchers and human-centered Council access approved report versions within permissions; NextCouncil retains protected oversight reports and decisions. Public release requires separate human approval; safe reporting never grants raw source access. [NREP-A02](../NextReport/ANONYMOUS-OUTCOME-PUBLICATION.md) clarifies earlier responsibility table without changing historical evidence; analysis only.

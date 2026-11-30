# NextVoice — current state and future analysis

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

- Plan ID: NV-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P1 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextVoice) · [Existing roadmap](README.md) · [surveyjs/survey-library](https://github.com/surveyjs/survey-library)

## What and why
Individual feedback and human outcome inputs. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Proposed individual-level input service. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** SurveyJS form library (MIT) or approved NextForm interface; native service for feedback lifecycle and confidential records.
- **HCC-specific work:** Response/task/project assessments, accessibility, consent, baseline and follow-up; separate personal feedback from group surveys.
- **Dependencies:** NextForm, NextTask, NextProject, NextResult. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Feedback has three assessed tracks; no unnecessary task/project; protect identities; measure response time and user success. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

## 2026-11-29 decision supplement — feedback as an institutional trigger

**Decision / scope:** The founder confirmed the three-impact feedback model and authorized refining the criteria, responsibilities and tracking in the existing NV-A01 analysis. NextVoice is the institutional entry and trigger point for individual problems, notices, requests, wishes, complaints, ideas, objections and other feedback, not merely a collection system. This is analysis/documentation approval, not authorization to develop or deploy. The existing milestones, measurement use case and candidate choices are preserved.

**Existing evidence reviewed:** [NextVoice specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextVoice/README.md) (blob `2176c634c02cca07fc4f5d9505e7584a1a7b91da`), [NextTask specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextTask/README.md) (blob `89691ae818c8e0eb96755c02a1f03a52865be5f5`), [NextProject specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextProject/README.md) (blob `753d429bdb2c4d0df59646faba442bf758facf44`), [NextResult specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextResult/README.md) (blob `9eb4a11e5cda0b15592e69715d8df1c101964983`), and [participatory-governance research](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAgora/article/participatory-governance-to-institutional-transformation). These establish proposed architecture, not deployed functionality or empirical results. This supplement operationalizes the already documented model rather than creating a new project.

### Three independently assessed impacts and routing criteria

| Impact | Trigger / decision criterion | Responsibility and closure |
|---|---|---|
| 1. Information / response | An informational question, notice or request can be satisfied with a meaningful factual answer; assess this track for every feedback, including when action is needed. | Responsible institutional unit records a reasoned response; NextMessage is the proposed communication channel. Close an information-only case after recorded delivery and documented no-task/no-project decisions; enable correction or reopening. |
| 2. Operational assignment | The problem needs concrete action within existing authority, processes and resources and has an identifiable responsible unit. | Responsible unit confirms the assignment; NextTask owns task ID, assignee, due date, progress, outcome and completion evidence. Return status to NextVoice; completing a task does not by itself resolve the underlying problem. |
| 3. Transformation project | Validated recurring/structural deficiency, cross-unit root cause, persistent failure after routine remedies, or need for a change to infrastructure, policy, technology or organizational process. A single serious credible structural issue may qualify; popularity or an arbitrary count must not be a gate. | Authorized institutional owner evaluates a project candidate in NextProject; requires documented need, linked source feedback, affected people, baseline, alternatives, risks, resources, owner and expected human benefit. Project launch requires separate human authorization, e.g. NextApproval; decline or defer with recorded reasons. |

All three assessments are mandatory for actual feedback, not all three actions. Task and project tracks may run in parallel; an urgent case should be escalated promptly without waiting for clustering. No artificial tasks, automatic project launches, or closure merely because feedback was forwarded. Individual outcome-measurement inputs remain separate and do not automatically create cases.

### From repeated deficiencies to project candidates

1. NextVoice registers each individual submission and provides an authorized case ID and status. Record topic, affected service/unit, reported problem, urgency, evidence references and visibility; collect only the necessary personal data.
2. Triage: a responsible unit verifies classification, redirects misrouted submissions, handles urgent safety/rights cases through competent channels and documents each impact decision. AI may suggest language support, categories and related cases via NextAI, not make consequential decisions.
3. Correlate related submissions by affected service, problem/root-cause hypothesis, location/time where justified, recurrence, severity, burden and unresolved remedies. Human validation is necessary to avoid merging unrelated problems or suppressing minority reports. Preserve each original record and its own response; expose only permitted, minimized aggregate evidence.
4. Escalate justified structural clusters to a project candidate, without a fixed universal frequency threshold. Define service-specific recurrence windows and risk/benefit thresholds with affected people and accountable owners before a pilot; record rationale even for a single severe case. Where a project already addresses the issue, link to it rather than duplicating the project; document whether additional action is needed.
5. Route operational work through NextTask, project governance through NextProject/NextApproval and communication through NextMessage; NextFlow may coordinate the authorized transitions. NextVoice retains the original feedback and links; modules remain independent systems of record.
6. Return authorized progress, reasons, assigned unit, task/project status, outcomes and appeal/reopening options to the submitter. Use NextResult to evaluate actual outcomes from individual follow-up, appropriate NextVote collective data and verified institutional evidence; Next Human AI may provide a human-benefit/rights review where warranted, without replacing institutional authority.

### Traceability, detection and safeguards

Track states such as received, under assessment, assigned, waiting for decision, response delivered, resolved, closed with reasons, and reopened; track each impact separately as pending, not needed (reason required), accepted/linked, in progress, completed, deferred or escalated as applicable. Store stable feedback/assessment/link identifiers, reasons, timestamps, responsible human/unit, references, decision/approval history and safe submitter-visible views. Prevent duplicate actions through validated linkage and idempotent integration; preserve audit events in NextLog. Access and retention rules must be defined and validated before implementation; keep identities and sensitive content protected; do not publish raw case data. Localization must support English default and Turkish, German and Arabic selectable languages.

### Proposed acceptance and human-benefit tests (not executed)

- Information-only submission: delivered answer, clearly documented task/project not needed, no fabricated work.
- Actionable one-off issue: assigned NextTask item, owner/date/evidence, status returned; no unwarranted project.
- Repeated structural issue: multiple distinct records linked to one candidate; human review verifies correlation; separate project approval before launch; immediate tasks remain possible.
- Single credible high-impact issue: promptly escalated even without repetition; no popularity bias.
- Unrelated similar wording, duplicate/spam, misclassification and challenge cases: prevent false grouping and duplicate work, preserve genuine reports and corrections.
- Confidential case and outcome-only measurement: enforce access and purpose separation; no unnecessary case creation or identifiable public disclosure.
- Completed intervention: linked baseline/follow-up and NextResult assessment of problem recurrence, response/resolution time, accessibility, affected people’s actual time/cost burden and adverse impacts. Measure classification errors, routing delay, incomplete assessments, resolution/reopening rates and user understanding; stratify where lawful and methodologically justified. Define thresholds, samples and measurement windows before testing. Counts of closed submissions, tasks and projects do not establish human benefit.

**Next work:** Specify the role matrix, event/interface contracts, data/privacy model, escalation rules and service-specific measurable decision criteria with authorized stakeholders; then obtain separate implementation authorization. AI-assisted analysis refinement; founder authorization for documentation recorded on 2026-11-29. Independent reviewer and implementation owner remain to be designated; no service, deployment or tested outcome claimed.

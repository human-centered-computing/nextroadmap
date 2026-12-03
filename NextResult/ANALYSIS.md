# NextResult — current state and future analysis

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

- Plan ID: NR-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextResult) · [Existing roadmap](README.md) · [postgres/postgres](https://github.com/postgres/postgres)

## What and why
Measure actual human outcomes. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Design and evaluation algorithm only; no running service. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Native Spring Boot/PostgreSQL outcome records; statistical tooling as warranted; NextView visualization not substitute for evaluation.
- **HCC-specific work:** Baseline/follow-up indicators, uncertainty, qualitative and quantitative evidence, adverse effects and group distributions; independent verification.
- **Dependencies:** NextVoice, NextVote, NextProject, NextAudit. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Compare real baseline to follow-up; distinguish expected, observed and verified benefit; negative and missing results recorded; no claim without evidence. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

## 2026-11-29 decision supplement — evidence of actual human benefit

**Scope and decision:** The founder approved refining NextResult as the cross-cutting human-benefit evaluation layer after NextVoice (#19), NextTask (#20) and NextProject (#21). Preserve NR-01 and the existing algorithm and safe-publication design. This is analysis/documentation authorization only, not authorization to develop, deploy, collect real personal data or publish case results.

**Existing evidence:** [NextResult specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextResult/README.md) (blob `9eb4a11e5cda0b15592e69715d8df1c101964983`); [human–AI evaluation algorithm](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextResult/EVALUATION_ALGORITHM.md) (blob `c3efe77e79fecf02f455dad3e1651845bf40bc26`); [publication policy](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextResult/PUBLICATION_POLICY.md) (blob `c4e61e3eaf63a9530bf16a0ae6cd2f4cc184d4b0`); [assessment template](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextAgora/discussions/human-centered-impact-assessment/ASSESSMENT_TEMPLATE.md) (blob `f82a803666a9f2d334832416d943fee4573c6fca`). These are proposals, not a validated algorithm or running service. A separate HCC NextResult repository was not accessible by the queried name.

### Four governing principles

1. **Actual effect, not claimed benefit:** Distinguish activity (work done), output (delivered result) and human outcome (change experienced by people). Separate expected benefit, observed outcome and independently verified benefit; a completed task/project, AI score or contribution count is not evidence by itself.
2. **People and rights:** Identify beneficiaries, affected groups, people not reached, and possible adverse impacts; respect safety, dignity, fairness, accessibility, privacy and participation rights. Do not average away harms or compensate for serious rights violations with an aggregate benefit score.
3. **Evidence and uncertainty:** Specify question, baseline, comparison method, indicator units, time window, source/provenance, sample/coverage, qualitative testimony, missing data, alternative explanations and limitations. A measured association is not necessarily causal; absence of evidence is not evidence of no benefit.
4. **Independent validation:** The producer cannot self-certify benefit. An appropriately qualified human reviewer, independent of the assessed work, checks evidence, method, rights and uncertainty; record decision, dissent, conflict-of-interest checks, revisions and appeal. Founder retains final roadmap decisions; this does not substitute for independent validation of real-world outcome claims.

### Assessment stages and candidate measures

- **Before:** NextRoadmap/NextProject defines intended affected groups, baseline, expected outcomes, safeguards and a proportionate evaluation plan. Record targets, units, sampling and comparison strategy in advance; if no reliable baseline exists, mark it missing rather than invent one.
- **During:** NextVoice collects purpose-specific individual experiences separately from complaints; NextVote provides appropriate collective surveys/consultations and separately governed voting decisions. NextTask/NextProject supply execution and delivery evidence. Monitor harms, barriers and changing conditions; stop/escalate serious risk through competent authority.
- **After:** NextResult links permissible evidence, compares with baseline and targets, reports change and distribution per domain, examines rival explanations and evidence quality. NextAI supports translation/coding/analysis; Next Human AI independently assists human-benefit/rights review; NextAudit corroborates evidence/provenance. No AI final approval.
- **Review and follow-up:** Independent qualified human validation leads to a scoped conclusion and authorized decision: continue, correct, redesign, reassess, pause or stop. Return permitted findings to the source record and people; define follow-up for durability and recurrence. NextCouncil/Human-Centered Review Council is a proposed escalation/oversight layer, not an activated institution.
- **Publish safely:** The existing publication policy governs the distinct protected result and safe public summary. Separate IDs; no raw records, identifiable case links or secret individual ballots; review linkage, small-group, repeated-release and inference risks. Publish only lawful, safe aggregates after separate human approval; otherwise suppress or withhold. Corrections, withdrawal and audit trail are required.

| Candidate domain | Example measurement (choose only when relevant) |
|---|---|
| Problem resolution and durability | Recurrence per defined exposure period; verified resolution proportion; later follow-up. |
| Time and economic burden | Minutes per completed service, direct cost per affected person, distribution and accessibility of savings. |
| Accessibility and inclusion | Successful access/completion by relevant groups, barriers and who remains unserved. |
| Safety, rights and dignity | Recorded adverse events, credible rights concerns, safeguards and qualitative experience; serious unresolved violations are blockers, not score offsets. |
| Quality of life / lived experience | Co-designed validated or explicitly exploratory instruments; narratives, uncertainty, nonresponse and distribution. |
| Institutional effort and sustainability | Intervention and maintenance resources, opportunity cost and feasibility; distinguish input/output from human outcome. |

For comparable numeric indicators, report actual baseline and follow-up in their units, absolute change and relative change only if meaningful and denominator nonzero; specify direction of improvement, sample and uncertainty. Illustrative: a population's median service time declining from 40 to 25 minutes is a 15-minute (37.5%) reduction in measured time, not automatically a 37.5% causal increase in human benefit. Use credible comparative designs where possible. Qualitative evidence and rights checks remain separate; no universal benefit percentage, weights or threshold is approved.

### Record and system boundaries

Stable result ID and intervention/source links; affected groups and scope; owner, producer and independent reviewer; baseline, expected outcome, indicator definitions and direction, evidence sources/versions/permissions, measurement periods and method; domain outcomes, distributions, adverse effects, confidence/uncertainty, competing explanations and dissent; recommendation, authorized decision, corrective owner/due date, review and reassessment; separate public release ID/status and audit trail. Results may be not assessed, assessment planned, in progress, insufficient evidence, improvement supported, mixed, harm supported or reassessment required. Label verified benefit only when supported by appropriate independent evidence and review.

NextResult owns assessment, not feedback intake, project delivery, task completion, model access, or institutional decision authority. NextVoice owns feedback and individual measurements; NextVote group evidence/authorized decisions; NextTask/NextProject execution evidence; NextRoadmap analysis; NextAudit evidence verification; Next Human AI specialist oversight; NextLog audit trail; NextReport/NextView authorized reporting. NextContribution's effort and contribution are distinct from measured human benefit. Keep stable references, idempotent updates, least privilege and retention limits; never join identifiable experiences to secret ballots. English default, Turkish, German and Arabic selectable.

### Proposed acceptance and validation (not executed)

- Synthetic cases with supported improvement, mixed outcomes, unresolved harms, no baseline, selection bias, conflicting testimony, and no evidence; reject unsupported causal or verified-benefit claims and recognize minority harms.
- Trace a response, task, project or lawful collective decision to evidence and a reviewed domain-specific result, preserve the three feedback tracks, distinguish actual closure from benefit verification, and send permitted follow-up to source records.
- Verify independent review, conflict checks, evidence provenance, version/revision, dissent, challenge and correction; block unauthorized data access and publication, including re-identification and ballot linkage.
- Offline compare human-only, deterministic checks and AI-assisted evaluation on predefined synthetic/reference cases, measuring consequential error detection, reviewer agreement, time/cost and outcome interpretation by affected groups. Predefine thresholds, sampling, holdout cases and review requirements before an approved pilot. Algorithm/rule revisions need versioned testing, human approval and rollback, not self-deployment.
- No actual impact, validated metric, privacy guarantee, selected technology or executed test is claimed.

**Next work:** Define indicator catalog and evidence-strength rubric with affected people and qualified reviewers, role matrix, protected schema, integration and release contracts, pilot methodology and decision thresholds. The proposed Spring Boot/PostgreSQL stack remains a candidate requiring exact version/licensing, privacy and security review. Independent reviewer and implementation owner remain unassigned. AI-assisted documentation; founder approved the four principles and roadmap changes on 2026-11-29.

## 2026-12-01 — NV-A02 closure usefulness input

[NextVoice NV-A02](../NextVoice/LIFECYCLE-AND-BENEFIT.md) proposes owner-confirmed closure and a separate versioned integer 1–10 usefulness statement. The owner, including the beneficiary of a Center-created case, supplies the answer; Center, representatives and AI cannot proxy it. Declined/cannot-assess/pending/nonresponse are distinct and never imputed as 0 or 10. Closure confirmation and rating are independent.

NextVoice owns source statements; NextResult receives purpose-limited institution/case/assessment/solution-revision references, scale version, response method/time and rating or nonrating reason, with correction/withdrawal/retention propagation. Exclude unnecessary identity/contact details and internal unit notes. Linked projects reference the same assessment rather than duplicating people/evidence. Interpret it as self-reported usefulness, not causal or independently verified benefit. Combine baseline, recurrence, actual outcomes, harms, uncertainty and independent review; report distribution, response rate and missingness. AI/human/hybrid method is context, never self-certification. This is a planned input contract, not collected scores or a new validated scoring algorithm. Preserve NR-01 and prior evidence standards.

## 2026-12-01 — authorized local implementation

[Delivered pilot, source revisions and executed evidence](../NextVoice/LIFECYCLE-IMPLEMENTATION.md). Draft-project linkage, owner closure/usefulness and NextResult transfer are active locally. NextAI remains assistance/human review with model connection explicitly deferred by the user. Earlier analysis remains historical planning; the execution record identifies remaining stages.

## 2026-12-01 sequencing and oversight

Under [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.md), NextResult follows initial working NextDeveloper and independently validated NextHuman. NextResult owns observed benefit/outcome evidence, compared with expected benefit and baseline; NextHuman independently reviews the process and conclusions, rights/harms, uncertainty and evidence. It does not replace empirical measurements or human review. Preserve NR milestones; planning only.


## 2026-12-03 — software experience evidence through NextSupport

Per founder instruction, [NSUP-A01](../NextSupport/ANALYSIS.md) defines NextSupport as the common intake for voluntary existing-software evaluation, while NextVoice and NextVote retain their established broader institutional/individual/collective roles. NextResult compares versioned before/after evidence: authorized evaluation aggregates, separate technical metrics and independent evidence. Preserve instrument/version, denominators, missing/declined responses, sampling bias, accessibility, harms, and source provenance; suppress small cells and prevent double counting. Ticket closure or ratings alone do not demonstrate benefit; no personal performance ranking. NextNotify is a proposed pilot (pending its separate review). Existing NR plans and NextVoice declaration scale remain unchanged. AI-assisted planning, independent review and implementation authorization pending.


## 2026-12-03 — separate evaluation objects and measurement instruments

Per founder clarification [NSUP-R06](../NextSupport/ANALYSIS.md), distinguish (A) NextSupport existing-software usefulness/usability, (B) NextSupport technical-assistance experience, (C) NextVoice feedback-response/solution usefulness (existing voluntary 1–10 under NV-A02), and (D) independently measured actual human outcomes. Keep source, object ID/type and revision, instrument/scale version, response distribution, denominator, missingness and collection method separate; do not normalize and blend them into an opaque single score. Use evidence linkage for related interventions without double counting or equating technical support resolution with institutional response success. NextResult still evaluates outcome evidence and harms independently. No new data collection, tested measurement or implementation authorization claimed.


## 2026-12-03 — evidence by NextVoice institutional context

[NV-A03](../NextVoice/INSTITUTIONAL-PARTICIPATION.md) differentiates information usefulness and search effort, institutional process completion and burden, structural transformation baseline/follow-up, and contextual individual experience about an existing project before/during/after delivery. Preserve NextVoice response/solution 1–10 usefulness as its own self-reported construct; separate project-impact observations and independent evidence, software/support assessments from NextSupport, task/project completion and NextVote collective evidence. Track revision, sample, denominators, missingness and harms; no multi-project double counting or causal claims from scores alone. Proposed evidence extensions, not verified new measurement.


## 2026-12-03 — separate outcome evaluation from anonymous report delivery

Founder clarified that NextResult is the authoritative **actual human-benefit measurement/evaluation** layer; NextReport is the publication/reporting layer for authorized anonymous data, charts and analytical reports used by researchers and the human-centered Council. Preserve protected source assessment and existing safe-publication policy; NextResult produces purpose-limited candidate aggregates/approved safe packages with outcome status, version, method, baseline, uncertainty and harm, not direct raw public access. [NREP-A02](../NextReport/ANONYMOUS-OUTCOME-PUBLICATION.md) defines release review, audience-specific approved snapshots, access controls, accessible exports and correction. NextReport cannot alter findings or certify benefit, and no public release or direct raw-data access follows from measurement. Protect evidence and distinct constructs; separate human approval. Existing NextVoice usefulness pilot stays self-reported evidence. No new implementation or empirical finding.

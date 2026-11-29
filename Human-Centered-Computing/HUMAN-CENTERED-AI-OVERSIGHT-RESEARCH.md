# Human-centered AI: contribution, independent oversight and speed

[English](HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.md) · [Türkçe](HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.tr.md)

- Research ID: HCC-R01, revision 1, 2026-11-29.
- Status: Proposed research and analysis only; proposed priority P0, no deadline or implementation authorization.
- Canonical project: [HCC portfolio analysis](ANALYSIS.md). Private planning evidence; no new project or runtime is established.
- Decision owner: HCC human maintainer. Accountable human researcher and independent reviewer to be designated. User-originated research questions; AI-assisted synthesis and experimental design pending human review.

## 1. Human need and unified research question

AI-assisted production can obscure intellectual and practical human contributions, combine expertise beyond any one reviewer's competence and create a review backlog. People need meaningful recognition, reliable oversight, timely decisions and actual benefits without loss of agency, rights or safety.

**Can a human-centered AI system help assess human contribution from defensible evidence, support qualified independent humans in auditing multidisciplinary AI outputs at a sustainable pace, and evaluate the resulting human benefit without transferring decision authority to AI?**

| Research problem | Research question | Hypothesis to test |
|---|---|---|
| RQ1 — Human contribution | How can AI assist automated collection, grouping and contextual assessment of actual human contributions in mixed human–AI work? | Evidence-backed suggestions improve attribution coverage and reduce reviewer effort without increased misattribution or surveillance. |
| RQ2 — Expertise and independent oversight | How can the Human-Centered Review Council (HCRC) assess outputs spanning domains, including when no individual has all required expertise? | Evidence-linked domain decomposition, reproducible checks and qualified independent escalation improve issue detection and decision traceability. |
| RQ3 — Speed | Can a human-centered AI review assistant safely reduce end-to-end review time while preserving human oversight? | Parallel preparation, risk-based routing and independent verification reduce human effort and elapsed time without worse detection of consequential errors. |

Human benefit is the cross-cutting primary outcome, not a fourth technical score. Speed, throughput, technical quality and contribution scores are not substitutes for demonstrated benefit.

## 2. Baseline and gaps (documents examined 2026-11-29)

- [NextContribution NCT-03](../NextContribution/README.md) already defines meaningful contribution units rather than commit counts, six contextual criteria with human benefit primary, unknown/N/A, independent verification and appeals (observed blob: 83645e621434eec64253b829dad94d3050ffc9ed). No working service or validated automation is established.
- [HCRC founding workspace](https://github.com/human-centered-computing/human-centered-review-council/blob/main/README.md) establishes proposed human-led governance: qualified, independent authorized members can review ordinary cases asynchronously; serious risk or disputes escalate. No formally appointed members or active mandate (observed blob: 84f8d898f36527d6dd2ebd87948c5b2843ff7e1a).
- [NextCouncil NC-01](../NextCouncil/README.md) is the existing proposed case-review application. It supports evidence, scope, reasoned human decisions and appeals by design; no active service (observed blob: a76e110faafd23e45b3ca31aef31823e3c14c6a3).
- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper/blob/main/README.md), [NextAI](../NextAI/ANALYSIS.md), [NextAudit](../NextAudit/ANALYSIS.md) and [NextResult](../NextResult/ANALYSIS.md) describe planned delivery, AI adapters, independent audit and outcome evaluation. No integrated system, measured benefit or comparative review-speed data has been established by this analysis.

## 3. Alternatives and proposed architecture

Compare A: manual independent human review; B: deterministic evidence preparation/tests with human review; C: AI-assisted multidisciplinary preparation plus deterministic independent checks and human review. A separate specialist panel is an escalation path for all arms, not a substitute for competence. Study whether an existing provider-neutral model with retrieval/checking suffices before considering model training; compare local and approved hosted providers, exact model/tool versions, license and data terms, cost, energy, accessibility and maintenance. No new foundation model, vendor or Core selection is approved. Existing GitHub records and project tests are candidate evidence; no dependency license is certified here.

| Existing owner | Proposed responsibility |
|---|---|
| [NextDeveloper](../NextDeveloper/ANALYSIS.md) / NextCode | Collect authorized task evidence, revisions, AI disclosures and test references; preserve actual author versus uploader. |
| [NextContribution](../NextContribution/ANALYSIS.md) | Group meaningful contributions; propose evidence-linked NCT-03 rubric profiles, unknowns and confidence; permit contributor correction and independent verification. |
| [NextAI](../NextAI/ANALYSIS.md) | Provider-neutral human-centered review assistant: break output into domain claims, retrieve permitted evidence, flag unsupported assertions, generate counterexamples and explain uncertainties. |
| [NextSecurity](../NextSecurity/ANALYSIS.md) / [NextAudit](../NextAudit/ANALYSIS.md) | Reproducible tests and independent evidence/provenance checks; do not trust generated explanations or model agreement as proof. |
| [NextCouncil](../NextCouncil/ANALYSIS.md) / [HCRC](../Human-Centered-Review-Council/ANALYSIS.md) | Case intake/routing by domain, severity, delegated competence and conflicts; human reasoned decision, escalation, appeals, revisions and audit trail. |
| [Next Human-Centered Transformation Architect](../NextHumanCenteredTransformationArchitect/ANALYSIS.md) | Define human needs, participatory alternatives, beneficiary and harm indicators and outcome hypotheses; connect reviewed findings to NextResult, without replacing the Council or technical audit. |
| [NextResult](../NextResult/ANALYSIS.md) / [NextVoice](../NextVoice/ANALYSIS.md) | Baseline and follow-up beneficiary outcomes, feedback, adverse effects and uncertainty. |

Workflow: authorized task and consent → revision-specific evidence and attribution candidates → independent risk/domain decomposition and parallel evidence checks → prioritized review packet showing sources, gaps, conflicts and limitations → eligible independent human review or escalation/defer → reasoned human decision → outcome measurement, correction and appeal. Store references, stable case/contribution IDs, actor/role, evidence hashes/revisions, domain/risk, checks, model/tool versions, uncertainty, timings and review status; protected original evidence stays with authorized owners. No duplicative system of record.

AI cannot appoint, approve, sign or vote for the Council, authorize deployment, or adjudicate disputed human credit. Unresolved high-risk findings, unknown competence, stale/replayed evidence, conflicts, unavailable independent specialists or information gaps require deferral/escalation; more AI agreement cannot remove these gates. Use least privilege, data minimization, restricted evidence, retention, consent/correction mechanisms, independence from the production agent, adversarial/prompt-injection checks and independent human validation. Avoid automatic individual rankings, punitive monitoring, automated compensation and capture of raw private prompts by default. Provide accessible review packets and English canonical localization (German, Turkish, Arabic planned/support to be tested; RTL for Arabic).

## 4. Experimental design and proposed acceptance

Begin with synthetic low-risk cases; no real personnel evaluation or sensitive data. Include ideas with no commits, mixed authorship, multi-commit deduplication, ambiguous credits, multidisciplinary outputs with planted errors, stale/forged evidence, conflicting assessments and absent expert capacity. Have independent qualified humans adjudicate reference labels and disagreements; separate preparation and evaluation; compare A/B/C on matched stratified cases with randomized/counterbalanced reviewer order, fixed versions and blinded reference labels. Determine sample size, practical effect sizes, uncertainty intervals, adjudication and non-inferiority margin before the pilot. Report negative results, subgroup/discipline differences, outliers and limitations; a small pilot is not evidence of universal safety.

| Dimension | Baseline and measures | Candidate acceptance, subject to preregistration and human review |
|---|---|---|
| Attribution | Manual evidence coverage; precision/recall against adjudicated contribution records, false credits, missing/duplicate claims, time and correction rate | No duplicated contributions in fixture tests; unknown preserved; independently adjudicated accuracy no worse than manual arm; report uncertainty. |
| Oversight quality | Domain coverage, evidence correctness, severity-weighted error recall, false alarms, missed serious findings, reviewer agreement and traceability | All deliberately seeded critical blockers detected and escalated in approved synthetic fixtures; overall consequential-error detection non-inferior to manual arm within predeclared margin. No claim that real-world misses are impossible. |
| Speed and sustainability | End-to-end elapsed time including queue/escalation/rework, active reviewer minutes, p50/p95, throughput, compute/cost/energy | Exploratory target: at least 20% lower median active reviewer minutes vs manual, no worsening of consequential-error detection or rights safeguards; report end-to-end time and tail latency separately. |
| Human benefit | Baseline/follow-up reviewer workload, ability to understand/challenge decisions, contributor fairness/agency, beneficiary task outcomes and harms | Demonstrate observed improvement for defined beneficiaries separately from technical metrics; distinguish expected, observed and independently verified benefit; do not trade rights/safety for speed. |

Hypotheses are falsifiable: reject, revise or defer if evidence is weak, accuracy deteriorates, attribution is unfair, burden shifts elsewhere, automation bias rises, cost is disproportionate or serious risks remain. No actual measurements or promised improvement appear in this plan.

## 5. Research sequence and authorization

1. P0: Human review of research questions, existing authority boundaries, domain matrix, risk taxonomy and rubric; update canonical decisions only after review.
2. P0: Prepare synthetic benchmark, blinded reference labels, measurement protocol and test cases; independently review privacy, accessibility, attribution and acceptance thresholds.
3. P1: After separate human development authorization, scope a minimal prototype in the appropriate existing owners; compare manual/deterministic/AI-assisted arms; log costs, cases and limitations.
4. P1: Independently analyze results, reviewer burden, human benefit and failure modes; publish only appropriately redacted, approved reproducible findings. Revise hypotheses and safeguards.
5. P2: Consider expanded domain pilots only after independent review and separately approved governance, technical and privacy gates. HCRC appointments and operational activation remain separate human decisions.

This document supplements existing per-project plans; it does not change scope, repository visibility, licensing, council mandate, or approved milestones. Proposed review product is NextCouncil; no new application name is introduced. No implementation was undertaken. 

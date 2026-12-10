# Next Human AI — human-benefit oversight analysis

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

- Analysis ID: NHAI-A01, revision 1 — 2026-11-29.
- Status: analysis concept accepted for documentation by the user; proposed architecture and research, not implementation authorization.
- Project directory: NextHumanAI, private NextRoadmap. Independent implementation repository, model choice, accountable researcher and independent reviewer remain to be designated.
- Related: [HCC-R01](../Human-Centered-Computing/HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.md), [NextRoadmap governance](../NextRoadmap/ANALYSIS.md), [analysis template](../templates/ANALYSIS.md).
- Attribution: user-originated name, purpose and analysis decision; AI-assisted documentation and candidate evaluation design.

## 1. Human need and goal

Next Human AI is the proposed specialist AI for evaluating whether work is genuinely human-centered, regardless of whether its producer is a person, an AI, an automated system, or a hybrid team. Its primary research objective is **human benefit**, not AI productivity, conformity alone, or technical correctness. It must identify who benefits, how much, under what conditions, who may be harmed, and what supports each claim. Compare expected benefit at design time with observed and independently verified benefit after use. Unknown benefit is not proven benefit.

## 2. Verified current state and gap

[NextAI](../NextAI/ANALYSIS.md) (blob 0793f56a0860a213ef57fbf7bed43a917038e7a3) is the general provider-neutral AI integration layer. [NextCouncil](../NextCouncil/ANALYSIS.md) (blob 46af8e94224716aba490632ef37d8406a2718d7a) is the proposed human case-review and decision workflow. HCC-R01 (blob 208fb7d7c72107e4f5fb4496229f934253e93980) already proposes multidisciplinary evidence verification and review-speed experiments. Next Human AI is a newly named specialist analysis subject, complementing that historical research rather than replacing it. No independent runtime, trained model, validated metric suite or demonstrated human benefit is established.

## 3. Alternatives and reuse

Compare manual expert review, deterministic evidence and rights checks, and independent AI-assisted review with qualified human oversight. First investigate NextAI provider adapters, existing permitted models, retrieval and reproducible checks; compare against fine-tuning or a dedicated model only if an evidence-based gap warrants it. Assess exact model versions, terms/licenses, provenance, costs, resource use, privacy, accessibility and maintenance before selection. No particular model or vendor is approved.

## 4. Product and architecture

- NextAI: general access to AI models and tools, including authorized local and hosted providers.
- Next Human AI: dedicated human-benefit research and oversight policy, risk classification, evaluation and evidence-linked report generation. It evaluates work produced by AI, systems or people; producer identity is not a precondition.
- NextAudit / NextSecurity: independent technical verification, reproducible tests and provenance.
- NextCouncil / Human-Centered Review Council: independent qualified human decisions, escalation, correction and appeals. Next Human AI cannot approve its own output or act in place of authorized humans.
- NextResult / NextVoice: actual outcomes and affected people’s feedback (including harms); HCTA defines needs and participatory alternatives; NextRoadmap maintains planning and decision criteria.

Workflow: work/output + intended beneficiaries + authorized evidence → domain/risk decomposition → human benefit and harm assessment → independent verification and counterexamples → review report → human review according to risk → measured outcomes, correction and appeal.

**Required report fields** (revision-specific, with permitted evidence links):

1. Human need, benefit claim, beneficiary groups, baseline, measurable expected benefit, observed outcome and independent verification status.
2. Possible or observed harms, displaced burdens, rights, privacy, safety, fairness, accessibility, affected groups and mitigations; serious rights/safety violations cannot be offset by aggregate benefits.
3. Evidence, sources, assumptions, missing evidence, measurement method, uncertainty and alternative interpretations; do not represent model-generated reasoning as evidence.
4. Traceability: output/artifact revision, reviewer/version, input/evidence references, deterministic checks and results, timing, decision rationale, next action, responsible human and review/appeal status.

Recommendation classes: **suitable**, **conditionally suitable** (specific corrections, owner, verification and re-review required), **not suitable** (blocking harms or unmet requirements). Insufficient evidence or expertise requires deferral/escalation, never a positive recommendation by default. Recommendations are not human approval. Low-risk and reversible preparation may be automated under a human-approved policy; consequential or unresolved moderate/high-risk cases require qualified independent human review. Preserve rollback, correction and appeal. Separate the producer from the reviewer; use independent evidence and human checks even if models agree. Apply least privilege, evidence access controls, minimization, retention, localization (English canonical; Turkish, German and Arabic support to study), accessible reports, and defenses against manipulated evidence and automation bias.

## 5. Proposed work and sequencing

1. Define an outcome-oriented human-benefit rubric and risk taxonomy with affected people and independent human reviewers; specify indicators, baseline, measurement period, rights constraints and examples.
2. Establish a synthetic benchmark of human-, system- and AI-produced outputs, including superficially beneficial work with hidden harms, no evidence, competing beneficiary interests, and planted multidisciplinary errors.
3. Compare manual, deterministic and independent AI-assisted review with blinded reference labels, fixed model versions and predeclared acceptance criteria. Evaluate report comprehension and correction.
4. Only after separate implementation authorization, prototype the report-generation interface and integrate permitted NextAI, NextAudit, NextCouncil and NextResult contracts; no duplicate evidence stores.
5. Measure real benefit in a separately authorized pilot, collect stakeholder feedback, record negative results and revise the rubric. Avoid deploying or generalizing before independent review.

## 6. Acceptance and impact

Measure relevant beneficiary outcomes (e.g., task completion, time burden, access, safety, ability to challenge decisions), distribution of benefit and harm, evidence validity, consequential error detection, report comprehension, review time and cost. Separate expected, observed and verified outcomes. Require all seeded critical blockers to be detected/escalated on agreed synthetic fixtures, no unsupported verified-benefit claim, no AI-only consequential approval, correct handling of missing evidence, traceable correction and no material deterioration of consequential-error detection against the manual baseline within a preregistered margin. Test a reduction in reviewer time as a hypothesis, not proof of human benefit. Specify thresholds, sample size and uncertainty before experiments. No real benefit is yet measured.

## 7. Review and decision

The user named Next Human AI and established human-benefit oversight for work by AI or systems as its focus; the analysis concept is accepted for written roadmap work. Human-produced work is included as an equivalent evaluation subject. Model/architecture details, independence arrangements, metric thresholds, repository creation and implementation await separate review/authorization. The independent human reviewer and repository owner are not yet assigned. Preserve HCC-R01 and prior project decisions.

## 2026-11-29 architecture clarification — proposed relationship to NextHuman

The founder requested an independent human-centered AI structure. [NextHuman](../NextHuman/ANALYSIS.md) proposes the umbrella architecture and orchestration; this NHAI-A01 remains the canonical specialist human-benefit research/evaluation method. This relationship is proposed for review, not a rename, replacement or second competing implementation. NextAI remains the shared technical AI layer; independent qualified humans retain decision authority. Existing research decisions and separate implementation authorization requirements are unchanged.


## 2026-12-01 — NH-P01

Preserve this specialist research method and apply it to the proposed independent [NextHuman NH-P01](../NextHuman/LOCAL-AI-PILOT.md) Docker pilot. Initial local model Qwen3-8B-GGUF via llama.cpp; optional AnythingLLM is an interface/retrieval candidate. Model effectiveness is not demonstrated; research acceptance criteria remain unchanged. Benchmark against manual and deterministic checks; escalate missing evidence.

## 2026-12-01 — NC-NH-01: Council reporting destination

The specialist methodology is used by NextHuman as the AI system supporting NextCouncil. Every generated review report or specialist finding is kept in the appropriate NextCouncil case and contributes to a single consolidated, revision-linked report presented to the authorized human Council. Preserve source findings, uncertainty, counterevidence and checkpoint history; the human Council's own report and decision are distinct from AI recommendations. No AI-only approval or implementation authorization. See [NC-NH-01](../NextCouncil/ANALYSIS.md).

## 2026-12-09 — Build roadmap for an explainable Human AI

Proposed, not implemented or authorized for implementation. [NextAgora discussion](https://github.com/human-centered-computing/nextagora/blob/main/NextDiscussion/human-centered-transformation-architecture/governance/digital-and-ai-governance/human-ai-oversight/README.tr.md). Preserve NextHuman as umbrella, NextAI as provider adapter, and NHAI-A01 as the specialist oversight and outcomes method.

1. **Define purpose and boundaries.** Choose one low-risk service, such as evidence-linked document review. Identify affected people, baseline, expected benefit, prohibited harms, data boundaries and an accountable human owner. Deliver a charter and shared case schema.
2. **Build the inspectable core without an LLM dependency.** Use a versioned policy and state machine: proposal → evidence check → approval if required → execution → independent verification → outcomes. Capture rule IDs, evidence references, uncertainties and who may act. Make decisions reproducible and provide defer, deny, correct and rollback paths. This is not a claim to expose latent model reasoning.
3. **Add enforced authority and concise approval.** Give only the executor tool access; bind approvals to the exact action, scope, target, version and expiry. A material change requires renewed approval. Let authorized humans approve, reject, amend or defer. Record decisions via proposed NextCouncil/NextAudit boundaries, separate from model recommendations.
4. **Connect helpers through NextAI.** Start with one provider and typed proposals; add hosted or local providers only within approved data boundaries. Helpers cannot expand permissions or verify themselves. Check sources and receipts independently; unresolved or missing evidence triggers abstention or escalation. The core remains operational when a provider is switched off.
5. **Close the loop through NextResult.** Establish a baseline before use, review benefits and harms with affected people, distinguish observation from causal attribution, and use verified findings to improve, stop or scale the workflow.

### Open-source reuse analysis

- [Open Policy Agent](https://github.com/open-policy-agent/opa) is the first candidate for versioned authorization rules and decision logs. It does not enforce access by itself: the executor must enforce the decision, protect logs, and verify approval binding.
- [OpenTelemetry](https://opentelemetry.io/docs/) is a candidate for event correlation; trace records do not certify truth, consent or benefit. Minimize and redact sensitive telemetry; use existing NextAudit contracts instead of creating a parallel audit system.
- [InterpretML EBM](https://interpret.ml/docs/ebm.html) is a candidate when a narrowly scoped prediction actually needs learning. It can explain its own feature contributions; it cannot explain an external LLM, prove causality, or replace approval. Compare against simple rules first.

Build ourselves: human outcome rubric, evidence contract, an accessible and non-coercive approval interface, and responsibility/appeal rules. Verify licensing, version, cost and deployment constraints before adoption. Test each stage as a release gate, not as a substitute for building: unauthorized action blocked, invalid evidence rejected, changed action reapproved, and outcomes independently reviewed.

[First build slice: inspectable document review](FIRST-BUILD-SLICE.md).

## Collaboration includes dissent and initiative

Human AI is a collaborator, not an obedient executor or a competing authority. It may independently raise a material error, unsupported premise, overlooked stakeholder or better alternative. Give the specific concern, evidence, uncertainty and a practical alternative. Human and AI proposals face the same evidence standard; the actor's identity is not proof. Preserve dissent when unresolved. Humans retain authorization for consequential action, not a claim to automatic factual correctness. Interrupt only when the point could change the decision; keep lower-priority suggestions available without demanding attention. Research lead: [Buçinca et al. on AI overreliance](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml). The study informs evaluation; it is not validation of this design.

## 2026-12-10 — Human development outcome

Add a learning-oriented mode to the proposed first slice: the human tries, the AI supplies a hint, alternative explanation or visual, and the human explains or applies the idea. Allow the learner to choose direct assistance or learning mode. Separate assisted task completion from improvement in independent capability; use a short baseline, later unaided task, transfer and time-to-mastery indicators. Treat faster learning as a hypothesis and track dependency and accessibility. A productivity gain is not evidence of learning; a non-teaching workflow may still deliver another measurable human benefit. [Next Education discussion](https://github.com/human-centered-computing/nextagora/blob/main/NextDiscussion/human-centered-transformation-architecture/human-centered-education/README.md). No implementation approval.

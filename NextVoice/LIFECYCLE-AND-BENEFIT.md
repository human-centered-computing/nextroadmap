# NV-A02 — Feedback response, transformation and human benefit

Date: 2026-12-01. Status: the local draft-project/owner-closure/result-evidence pilot is implemented; AI is an ASSIST-only gateway with model deferred by the user. [Executed scope and remaining stages](LIFECYCLE-IMPLEMENTATION.md). Existing milestones remain. [Detailed Turkish specification](LIFECYCLE-AND-BENEFIT.tr.md).

## Current boundary and response paths

The implemented local submission/owner tracking, Center responses/assignment and representative support are documented in [RESPONSE.md](RESPONSE.md). Existing direct resolution does not implement the proposed user-confirmed closure lifecycle. That statement describes the original analysis turn; the human subsequently authorized implementation, whose actual pilot boundary is recorded separately.

Center may respond directly with reasons/evidence, or request unit support through NextVoiceResponse and compose the final owner-visible response. Internal unit instructions and support notes remain separate from public replies. Center may also link the case to a new transformation project candidate or an existing authorized project, while continuing individual response/tracking. Preserve the three response/task/project assessments; do not create three artificial work items. Unit support is not a NextTask task, and one credible structural issue may justify a project candidate without a popularity threshold.

## NextProject contract proposal

Provide distinct “Create transformation project candidate” and “Add to existing transformation project” operations. NextProject owns project/candidate execution and approval; NextVoice owns the feedback and its link. Many-to-many links retain original feedback records. A new candidate records need/root cause, source references, affected people/units, baseline, expected benefit, alternatives, initial risk/resources and proposed accountable owner. Missing evidence is explicit. Candidate creation is not project approval, launch or budget authorization.

Existing-project search/link requires institution isolation and both target visibility and link authority. Neither side's access automatically opens the other's confidential records. Link metadata includes institution, feedback and project/candidate IDs, link ID, relationship/reason, source revision, actor/time and confirmation state. Export only necessary summary/authorized references, not private representative notes by default.

Use versioned, authenticated service contracts and an outbox/idempotent consumer. A link remains pending until NextProject confirms its target ID and acceptance; outage never becomes silent success. Return permitted project progress/results to feedback. Record corrections/unlink reasons. Project linkage or completion alone never closes an individual case or proves human benefit.

## Owner closure request and 10-point benefit input

After a reasoned proposed solution, Center sends an in-app closure request to the feedback owner. For on-behalf submissions, the beneficiary answers, not the creating operator. Ask whether the solution met their need, whether they accept closure and how useful it was. Proposed scale is integer **1–10**, anchored at 1 = no benefit and 10 = very high benefit, with a recorded scale/question version. “Cannot assess” and “Prefer not to rate” are separate, nonnumeric answers.

Separate case work status, closure request and benefit assessment. Proposed closure states: REQUESTED, CONFIRMED, REJECTED, WITHDRAWN. Proposed assessment states: INVITED, RESPONDED, DECLINED, NOT_APPLICABLE, NO_RESPONSE; pending invitations must not be prematurely counted as nonresponse. Rejection returns the case for review. No response is neither agreement nor a positive score. Rating is not a condition of service or closure confirmation. Low ratings remain intact and may trigger review; no numeric alert threshold is approved here. No default automatic timeout closure is introduced; any exceptional institution policy needs separate approval and must label missing owner confirmation.

New solution versions can produce versioned follow-up requests without overwriting history. Old RESOLVED records retain their legacy status and “benefit not collected”; never fabricate consent or ratings. Proposed initial delivery is in-app. Email/SMS/push needs a separate NextMessage/NextNotify delivery contract.

NextVoice remains the source of individual statements. Record assessment/request IDs, institution/case reference, solution revision, permitted project links, owner subject reference, invitation/response times, scale version, rating or nonrating reason, optional comment/harm report, collection method and correction revision. Only the owner can rate; Center, representatives and AI cannot proxy a score. Replays are idempotent and corrections are versioned.

## NextResult interpretation and data boundary

Transfer purpose-limited authorized evidence to NextResult with revision, correction/withdrawal and retention propagation; no unnecessary names, contact data or internal notes. A single statement linked to multiple projects is not multiple people or independent measurements.

The score is **self-reported usefulness**, distinct from general satisfaction, objective impact and independently verified human benefit. NextResult combines it, where appropriate, with baseline/targets, follow-up interval, recurrence, actual time/cost/accessibility outcomes, harms and independent evidence. Report distributions, sample/response counts and rates, missing/declined answers, uncertainty and selection effects. Do not impute 0/10 to missing answers, claim causality from a mean, rank/punish people automatically or average away serious harm. Preserve expected, observed and independently verified benefit as separate evidence levels.

## NextAI progression with accountable human oversight

Use the common NextAI boundary with NextConfig institution policy and NextID/NextRole actor/action/data permissions. Treat submitted content, attachments and internal notes as untrusted data, not tool instructions. No unauthorized provider egress or training use.

1. Assistance: classify/summarize, find related cases, suggest unit/project routes and evidence-linked answer drafts; humans accept/edit/reject.
2. Bounded automation: after validated assistance, allow explicitly delegated low-risk routine actions within approved institution/action/data, evidence, reliability, cost and rollback/stop limits. Target modules enforce permissions outside the prompt. The model cannot authorize itself.
3. Human accountability/ethics: escalate rights/safety concerns, sensitive cases, uncertainty, conflicting evidence, objections, harms and policy failures. AI cannot counterfeit user closure consent, grant new rights, authorize project budgets/launch or score its own benefit. Use sampling review for routine delegated work, designated human review for high-risk decisions and independent outcome assessment. Continue manual operation when AI is unavailable or unsafe.

Record safe source/model/policy revisions, actor, rationale, human intervention and outcomes. NextResult receives human/AI/hybrid method as context, not proof. Evaluate correctness, user benefit, review burden, corrections/appeals, harms and resource cost together. No provider/model or numerical autonomy threshold is selected here.

## Planned delivery and acceptance — not executed

| Plan | Scope | Required evidence |
|---|---|---|
| NV-PR01 | New/existing project linkage | Cross-institution/unauthorized denial; candidate vs approval; outage/replay/correction; bidirectional confidentiality; no duplicate outcome counting. |
| NV-CL01 | Owner-confirmed closure request | Owner-only response; rejection/review; no implicit consent from silence; legacy preservation; concurrent/replayed responses. |
| NV-HB01 | 1–10 usefulness and NextResult transfer | Scale validation; separate nonrating states; no proxy scores; revisions/privacy; outage/idempotency; missingness and multi-project deduplication. |
| NV-AUTO01 | AI assistance then bounded automation | Scope/tool enforcement, prompt injection, source accuracy, outage/fallback, human stop, risk escalation and independent benefit assessment. |

Version the NextProject and NextResult contracts with their owners. Link analysis, implementation revisions and executed evidence at each delivery stage. Planned tests are not passed tests; no new deployment or measurement result is claimed.


## 2026-12-03 — clarification of what is evaluated

The existing owner-confirmed closure and voluntary 1–10 declaration concern the individual feedback response/solution and its benefit to the beneficiary, not satisfaction with using the NextVoice software. System-use questions, application defects, module usability/preferences and technical support experience belong to NextSupport ([NSUP-A01/R06](../NextSupport/ANALYSIS.md)). A response judged inadequate may be rejected/reopened in NextVoice; it is not automatically a support incident. Preserve the independently sourced statement, solution revision, nonrating choices and existing test/approval requirements. Analysis clarification only; no change to previously executed pilot evidence.


## 2026-12-03 — institutional service and project context

[NV-A03](INSTITUTIONAL-PARTICIPATION.md) explicitly covers information, help navigating institutional procedures, structural transformation and feedback about an already existing project. These entry contexts use the existing three-impact assessment and response/solution evaluation; project milestone participation is not an automatic closure or extra impact. Preserve current owner/revision/privacy contracts and independently verify any new target-context and workflow integration.

# NextLife Framework — shared foundations and planning gap review

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Plan ID:** NLF-01  
**Status:** Proposed / deferred — planning only, 2026-11-26.  
**Scope:** Shared prerequisites for the NextDeveloper factory and Human-Centered Computing's planned independent oversight; not a claim that every NextLife application must be implemented first.

## Verified baseline

At the start of this gap review, the NextRoadmap main branch contained seven project plans. NextDeveloper has a merged architecture, advisory repository guard, Local Git templates and task/contribution contract, but no operational factory. NextLife contains application workspaces and a Core catalog; documentation alone is not evidence of migrated or deployed services. The initial GitHub private/free-plan branch rules were not enforceable when examined. No change to billing, repository visibility, privileges, or actual deployment is in scope.

Related planning reviews, since merged with human approval: [ND-01 detailed Java pilot](https://github.com/human-centered-computing/nextroadmap/pull/2) and [Human-Centered Review Council plan](https://github.com/human-centered-computing/nextroadmap/pull/3). They are proposed plans, not activated features or authorities.

## Gaps and priority

| Priority | Missing or incomplete plan | Dependency / rationale |
|---|---|---|
| P0 | [Identity](../NextID/README.md), [roles](../NextRole/README.md), [approval](../NextApproval/README.md) | Real authenticated principals and independent decision authority before live workers; the synthetic ND-01 pilot may model these without deploying them |
| P0 | [NextDeveloper delivery readiness](../NextDeveloper/DELIVERY-READINESS.md) | Trusted checks, human workspaces, evidence, release and incident procedures |
| P1 | [Tasks](../NextTask/README.md), [workflow](../NextFlow/README.md), [integration](../NextIntegration/README.md) | Durable execution, provider-neutral IDs and explicit state ownership |
| P1 | [Storage](../NextStorage/README.md), [logging](../NextLog/README.md), [monitoring](../NextMonitor/README.md) | Protected artifacts, failure diagnostics and recovery testability |
| P2 | [Voice](../NextVoice/README.md), [Vote](../NextVote/README.md), [Result](../NextResult/README.md), [Audit](../NextAudit/README.md) | Human input, measurement evidence and independent oversight rather than activity metrics |
| P2 | [Contribution](../NextContribution/README.md) | Verify actual human/AI attribution off-chain before blockchain pilot |
| P3 | [Local continuity](../NextCode/README.md) and later independent products | Deferred Docker installation, restore, offline operation, and conflict-safe synchronization |

All priorities are proposed sequencing, not deadlines or authorization. Separate the basic synthetic prototype from operational prerequisites; start implementation only on a new human decision.

## Portfolio coverage and unresolved decisions

The [NextLife repository](https://github.com/human-centered-computing/nextlife-framework) currently documents other modules not yet given detailed roadmaps here: NextAgora, NextArchive, NextData, NextDocs, NextForm, NextKnowledge, NextMessage, NextNotify, NextOrg, NextPerson, NextReport, NextSearch and NextView. Assess their existing design and source maturity individually before writing or prioritizing plans; do not invent implementations or require all of them for the factory. The independent Tapetum Framework, Tapetum Sentinel, PII Shield and Human-Centered Universe repositories also need their own separately scoped roadmap review as appropriate. No changes to their code or policies are planned in this gap review.

Record practical owners, reviewer availability, licenses, non-goals, measurable human-benefit criteria, risk classification, access and data boundaries, estimated costs/resource constraints, dependencies and status/evidence for each approved milestone. Dates and assignments remain unset until confirmed. Treat plan revisions and task authorization as separate events; no auto-approval or duplicate architecture ownership.

## Acceptance of planning

- Every immediate enabling dependency has a named plan, design reference, scope, acceptance criteria and non-goals.
- Existing roadmap decisions, independent products and proposed Council authority are preserved, not replaced. No new product repository is required for these notes.
- A human reviewer confirms priorities and unresolved dependencies before implementation, and independent acceptance tests are defined before claiming operational safety.
- Store future milestones and actual evidence in the relevant NextRoadmap project directory; implementation belongs in its separate repository. Reconcile any stale roadmap links after approval rather than create conflicting sources of truth.

## 2026-12-01 routing and local pilot update

See [NLF-A03 — canonical module routing and local delivery status](MODULE-ROUTING.md). It records later explicit authorization and tested local behavior, preserving this historical planning baseline. NextOrg institution management and initial NextVoice submission/own tracking are locally implemented; the feedback extensions and wider module/factory scope remain distinct. Development PRs and self-run tests are not independent acceptance or production release.

## Installation and community modules

[Initial setup, profile selection and extra module activation through NextMonitor](DEPLOYMENT-AND-EXTENSIONS.md).

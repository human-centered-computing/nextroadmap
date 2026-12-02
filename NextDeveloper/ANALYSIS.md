# NextDeveloper — current state and future analysis

- Plan ID: ND-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextDeveloper) · [Personal Core](https://github.com/muratdelen/NextDeveloper-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextDeveloper) · [Existing roadmap](README.md) · [backstage/backstage](https://github.com/backstage/backstage) · [temporalio/temporal](https://github.com/temporalio/temporal)

## What and why
Human/AI software factory. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Independent HCC repo contains planning, guard tests and role contract; prior personal Core is Backstage developer portal, not factory. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Backstage (Apache-2.0) as optional portal/catalog; Java/Spring Boot native domain, GitHub first; Temporal optional after domain pilot.
- **HCC-specific work:** Task/role workflow, independent revision-specific gates, human release control, native/upstream production tracks, contribution evidence.
- **Dependencies:** NextCode, NextAI, NextProject, NextContribution, NextAudit, NextResult. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Existing ND-01 through ND-10; run synthetic Java task/role acceptance first only after authorization; measure review effort/quality, not commits. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.


## 2026-12-01 — NH-P01

The founder directed planning for ChatGPT/Codex, Gemini and a local open-model worker on the personal iMac. Coordinate as interchangeable capability-scoped resources; e.g. Codex produces, Gemini challenges technically, independent NextHuman evaluates human benefit, rights and evidence. Routine reversible work may proceed under approved policy; human scope change, material risk and release gates remain. Use each module's independent workspace and stable provider contracts; no self-approval or autonomous deployment. See [NextHuman NH-P01](../NextHuman/LOCAL-AI-PILOT.md) for components, Docker portability, CPU/GPU limits, benchmark and independence. ND-01 and prior implementation order remain intact; planning only.


## 2026-12-01 — actionable factory/oversight pilot planning

The [NH-P02 backlog](../NextHuman/IMPLEMENTATION-BACKLOG.md) defines the local lab, evidence-based NextHuman evaluation and later three-resource factory integration. Existing ND-01–ND-10 sequence and separate implementation authorizations remain intact. The independent NextHuman and NextAI product repositories already exist; no new repository needed. This is planning only.

## 2026-12-01 decision — factory first

[ND-P01](FACTORY-FIRST-PLAN.md) is the new cross-module execution priority: build the minimal independently reviewed NextDeveloper workflow from natural-language demand first; activate NextHuman and human-value modules afterward. The founder does not manually orchestrate workers or tests. Preserve previous plans and future evidence contracts; NextHuman independently reviews the factory, contribution and outcome evaluations without owning their records. ND-01 remains deferred until separately authorized.

## 2026-12-02 — project-driven factory and maintenance intake

[ND-P02](PROJECT-DRIVEN-FACTORY.md) / [Türkçe](PROJECT-DRIVEN-FACTORY.tr.md) records the requested NextProject → natural-language need → twelve ordered roles → project-ID analysis file → real target product → local Docker / NextLife flow, with NextLog and NextSupport maintenance intake. The existing Java/persistent factory and local product integrations now exist; the older baseline above is historical. Live NextProject import, GitHub analysis publication, actual target checkout, durable twelve-stage orchestration and operational intake remain implementation gaps. No full pipeline delivery is claimed by this analysis.

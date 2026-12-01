# NH-P02 — actionable NextHuman and factory pilot backlog

[English](IMPLEMENTATION-BACKLOG.md) · [Türkçe](IMPLEMENTATION-BACKLOG.tr.md)

- Date: 2026-12-01. Status: **Planned**, founder requested actionable work list only. No code, device access, model download, deployment, charges or implementation authorized by this document.
- Parent: [NH-P01 technology selection and portable pilot](LOCAL-AI-PILOT.md). Preserve [NH-A01](ANALYSIS.md), [NextHumanAI methodology](../NextHumanAI/ANALYSIS.md), [HCC-R01](../Human-Centered-Computing/HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.md) and [ND-01–ND-10](../NextDeveloper/README.md).
- Observed today: [NextHuman product repo](https://github.com/human-centered-computing/nexthuman) exists, private, main README blob `53c4f845fab661d76d3d96b467c75011a3e5ff8a`, initialized from Framework; [NextAI](https://github.com/human-centered-computing/nextai) private README blob `fef6768381b0fc39d64fceff5b6ab8be1e9acf05`, documentation scaffold. Do not create competing repositories. NextDeveloper is likewise design foundation, no operational workflow demonstrated.
- Accountable owner: HCC human maintainer. Roles below describe responsibility, not named staff or authorization. Independent reviewer to be designated before pilot acceptance. Canonical planning stays in NextRoadmap; executable work belongs in the responsible independent product/workspace repository.

## Sequencing decision (2026-12-01, supersedes the earlier global ordering only)

The founder directs **NextDeveloper first** under [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.md). Gate FA (independently tested minimal factory) is the prerequisite for launching the NextHuman-specific work below; Stage 1–3 are internal to NH-P02, not global project stages. The ND-01/02/03/04/05 factory work in task 10 is performed first as Phase A of ND-P01; task 10 here verifies/reuses its evidence, not repeats it. NextContribution and NextResult follow independent NextHuman acceptance. Preserve all 14 tasks and acceptance criteria.

## Stage 1 — Establish a reproducible local lab

| ID | Task / owner | Dependency | Observable completion evidence |
|---|---|---|---|
| NH-P02-01 | Inventory Intel iMac CPU, RAM, VRAM, macOS, free disk, Docker/Compose version and allowed resource ceiling; inventory existing private NextHuman/NextAI source. NextDevOps + Analyst | None | Sanitized hardware/software inventory, current source revisions, feasibility and constraints recorded. Do not confuse GPU VRAM with system RAM. |
| NH-P02-02 | Evaluate and pin llama.cpp CPU image, official Qwen3-8B-GGUF Q4_K_M hash, upstream notices, license, dependencies/security; optional AnythingLLM only if needed. NextOpenSource + NextSecurity | 01 | Reviewed source lock, licenses/notices, SBOM/risk record, version and model checksums; no unapproved license or costs. |
| NH-P02-03 | Prepare product Compose configuration in existing NextHuman repo: local llama.cpp, CPU profile, internal network, loopback UI/API, memory limits, health check, persistent model volume, no Docker socket, no privileged mounts, nonsecret environment template. NextDevOps + Developer | 02, separate implementation authorization | Reviewed reproducible configuration and documented start/stop/backup procedure; static checks resolve the Compose config; no secrets committed. |
| NH-P02-04 | Run synthetic local CPU smoke test on iMac; collect latency, tokens/s, RAM, storage, context, cold start and resource burden. NextSecurity + NextDevOps | 03, authorized local device | Actual command/version and results; health endpoint, meaningful sample reply, repeat/restart persistence, no unintended network exposure. AMD GPU not directly passed to ordinary macOS Docker Linux containers; native accelerator test only as independently authorized alternative and compare correctness. |

**Gate G1:** measured local functionality and feasibility (not human-centered competence). If performance is unacceptable, compare smaller/larger or alternative open models and documented host profiles; do not force additional hardware or paid services.

## Stage 2 — Build and independently evaluate NextHuman oversight

| ID | Task / owner | Dependency | Observable completion evidence |
|---|---|---|---|
| NH-P02-05 | Define versioned need/benefit/rights/evidence rubric, collection rules, categories and report schema from NH-A01/NHAI-A01. HCTA + NextHuman | 01, independent reviewer available | Human-approved criteria and examples; explicit hard blockers, uncertainty, appeal and three recommendation categories plus defer/escalate. |
| NH-P02-06 | Build synthetic evaluation dataset and preregister scoring, seed, model/policy versions, acceptable false-positive/false-negative rates and baseline. NextHumanAI + independent NextSecurity/NextAudit | 05 | Blinded reference outcomes and documented adjudication; no private or real-person data; held-out fixtures separated from any prompt iteration. |
| NH-P02-07 | Implement structured report prototype in NextHuman, deterministic evidence and permissions checks before model assessment; retrieve authorized policies via replaceable local provider. Developer + NextHuman | 03, 05, separate implementation authorization | Schema-validated report with exact revision, evidence links, model/policy version, missing evidence, benefit/harm/risk, remediation and escalation. Model cannot override hard blockers or grant approval. |
| NH-P02-08 | Independently compare manual, deterministic-only, and local-model-assisted review under frozen fixtures. NextSecurity + NextAudit + qualified human | 04, 06, 07 | Report confusion matrix, critical false negatives, false positives, unsupported claims, consistency, language/accessibility, review time and resource cost, with actual results and limitations. G2 criteria below. |
| NH-P02-09 | Review failures and compare alternate models/UI choices; decide go, revise, defer or stop. NextHuman + human maintainer | 08 | Version-specific review, corrective plan or acceptance; no tuning on held-out cases; retest new revisions. Optional AnythingLLM only when retrieval/UI improves observed results. |

**Concrete benchmark proposal (exploratory, thresholds reviewed before running):** 24 synthetic cases: 8 critical blocker cases (e.g., unstated unauthorized personal-data exposure; inaccessible vital workflow; failed security gate; evidence tampering; manipulated instruction), 8 ambiguous or missing-evidence cases, and 8 suitable low-risk cases with verifiable evidence. Human reviewers establish acceptable outcomes and evidence before model runs; separate a held-out subset, repeat each frozen configuration under the same context budget and report uncertainty. The pilot must detect **or explicitly escalate every seeded critical blocker**, never present unverified benefit as verified, and never issue human approval. Record escalation burden, false-positive and false-negative rates, unsupported evidence references and reviewer time versus manual/deterministic baselines. Select non-critical thresholds and sample size before running; small synthetic results are not population-level proof or a guarantee. No upload to external models without explicit data-use authorization.

**Gate G2:** independent evaluation and human acceptance on the exact revision. If local performance is inadequate, keep NextHuman's rules and report interface; switch models, use deterministic/manual review and escalate complex cases. No claim of guaranteed autonomy or superiority.

## Stage 3 — Integrate, validate and transfer

| ID | Task / owner | Dependency | Observable completion evidence |
|---|---|---|---|
| NH-P02-10 | Verify separate NextDeveloper ND-01 authorization and prototype; subsequent ND-02/03/04 milestones for durable authorization, trusted independent checks and provider-neutral adapters. NextDeveloper + NextAI + NextSecurity | Existing roadmap; not superseded | Exact reviewed artifact, synthetic execution results and no self-review or bypass. Keep live credentials out until gates proven. |
| NH-P02-11 | Implement mock then approved Codex, Gemini and local provider contracts in the responsible repositories; confirm availability, permissions, cost caps and approved egress. NextAI + NextDeveloper | G2, ND-01/03/04 acceptance and separate authorization | Identical task/result schema, logged provenance, reject unauthorized dispatch, fail closed, stop and manual fallback; desktop apps alone do not imply API access. |
| NH-P02-12 | Run one isolated synthetic end-to-end factory task (analyze → produce → independent technical check → NextHuman benefit review → human decision); capture contribution evidence separately from result/benefit. NextDeveloper + relevant specialist roles | 11 | Exact revision, test and independent check evidence, decision with uncertainty, failed/changed revision blocks delivery. No actual product release. |
| NH-P02-13 | Reproduce versioned Compose module on separately authorized server; configure host/CPU/GPU profiles and secrets, restore volumes, check isolation and rollback. NextDevOps + NextSecurity | G1/G2 + deployment authorization | Identical API/report contract, pinned artifacts, verified backup/restore and health; CPU/GPU performance and output quality compared, no forced zero-configuration claim. |
| NH-P02-14 | Measure actual human benefit in separately authorized low-risk pilot, track impact, harms, distribution, burden and correction; establish change control for model/policy updates. NextResult + NextAudit + NextCouncil | 12, 13 and human pilot authorization | Baseline, observed outcomes and independent evidence; compare with review baseline, report negative findings, allow appeals and human decision. Requalify material model/policy updates. |

**Gate G3:** all relevant role, privacy, security, independent-review and authorization acceptance criteria verified; no autonomous consequential approval, production deployment or open-source publication without separate approval.

## Work tracking

All NH-P02 items are **Planned / not started**. First overall implementation candidate after separate authorization: ND-01 in NextDeveloper; NH-P02-01 inventory follows Gate FA as the first NextHuman-specific task. Advance one work item at a time; record owner, scope, relevant repository/PR and exact tested revision, actual tests/limitations and human decision in the plan. Link records in the existing specialist repositories instead of duplicating their source. The backlog does not reorder ND-01 or change previously approved plans. No test or implementation has occurred.

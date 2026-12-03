# ND-P01 — factory-first delivery and independent human-centered oversight

[English](FACTORY-FIRST-PLAN.md) · [Türkçe](FACTORY-FIRST-PLAN.tr.md)

- Decision date: 2026-12-01. Founder direction: first build NextDeveloper, then add independent NextHuman oversight and human-value modules (NextContribution and NextResult).
- Status: **Planned**, priority/order decision; no implementation, installation, model download, paid service or publication authorization. Existing ND-01–ND-10 and NH-P01/NH-P02 are retained. This decision governs their cross-module sequencing, not technical acceptance criteria.
- Accountable owner: HCC human maintainer; implementation and independent reviewers to be designated. AI-assisted documentation; founder-originated intent.
- Workspaces: [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper), [NextAI](https://github.com/human-centered-computing/nextai), [NextHuman](https://github.com/human-centered-computing/nexthuman); analysis belongs in NextRoadmap.

## Target operating model: state the need, not the implementation

The human describes the desired need/feature in natural language and supplies constraints, not a manual task breakdown, routing plan or test commands. NextDeveloper orchestrates the authorized entire software lifecycle. It identifies project context, asks only material scope/permission/ambiguity questions, prepares evidence-backed analysis in the existing NextRoadmap project directory, generates a plan and measurable acceptance criteria, delegates role-specific tasks, executes permitted changes in the product's independent repository, runs tests and obtains independent technical review. On a failed check, it returns the issue to the appropriate role and retries within explicit bounds; on an unresolved blocker, it stops and escalates. It returns the deliverable, exact revision, tests, limitations and review/decision status. No release or scope expansion without authorized human decision. The person can inspect, stop, correct or request changes.

| Step | Factory responsibility | Output |
|---|---|---|
| Intake | Record desired goal, constraints, project, accountable human, scope and intended benefit. | Stable request and task IDs, ambiguity/authorization checks. |
| Analyze and plan | Analyst and HCTA (human/AI/hybrid) investigate existing project evidence; Architect, Open-source and UX roles propose design where appropriate. | Canonical NextRoadmap analysis, alternatives, task graph, acceptance criteria. |
| Assign and execute | Orchestrator selects authorized humans, AI or hybrid workers by capability, scope, cost, privacy and availability; use isolated Git branch/worktree. | Versioned code/documentation, exact artifact references, attributable work segments. |
| Verify and correct | Independent test/security/review actors plus reproducible automated tests; no reviewer may approve their own work. Bound retries and re-check revised outputs. | Evidence, failed checks, corrections, blocked/escalated status or release-ready proposal. |
| Deliver | Show plain-language result, exact PR/revision, automated test outputs, remaining uncertainty, and human decision when required. | Independently reviewed proposal, never automatic consequential approval. |

## Phase A — NextDeveloper first

| Order | Existing milestone | Minimum usable increment and acceptance |
|---|---|---|
| A1 | [ND-01](ND-01-java-task-role-pilot.md) | Dependency-light Java task/role/state core, distinct human/AI/hybrid actors, scoped assignments, synthetic evidence and independent/human gates; all existing 12 acceptance tests. No real providers, API, deployment or actual product write yet. |
| A2 | ND-02 + ND-03 | Persistent workflow, idempotent events, operator intake/status, role and authorization boundaries, trusted independent checks, human stop/decision, isolated worker with no direct main/production authority. Prove recovery/denial and no stale/self approvals. Use mock or manual adapters until live integration authorized. |
| A3 | ND-04 and ND-05 | Provider-neutral NextAI-compatible contract; mock first, then separately authorized ChatGPT/Codex and Gemini or other suitable execution providers, subject to API access, cost/permissions and data policy. GitHub adapter, reproducible tests, independent review and bounded correction loop. Desktop subscriptions do not imply programmable access. One small synthetic native software change from plain-language request to reviewed PR (not merged/released automatically). |
| A4 | ND-05/06/07 + readiness | Confirm human can state a need, inspect status/evidence, pause/correct and accept or reject. Prove exact-revision output and failed-test handling on an isolated low-risk pilot. Validate open-source adaptation, UX and security where applicable. |

**Gate FA:** A working, tested minimal NextDeveloper pipeline can complete one synthetic/approved low-risk task without manual orchestration by the requester or requiring live NextHuman, NextContribution, NextResult, NextAudit or other unfinished NextLife services. Appropriate human review, ordinary technical security/testing and policy checks remain mandatory from the first stage; no dependency on unavailable oversight services or assumption that outputs are already demonstrably human-centered. Use stable contracts/temporary adapters, not competing permanent identity, contribution or impact stores. Keep product code in its own repository. GitHub main/release access remains human-controlled until genuine independent gates are proven. Complete A1 first when separately authorized.

## Phase B — NextHuman is an independent control layer

After Gate FA, activate [NextHuman NH-P01/NH-P02](../NextHuman/IMPLEMENTATION-BACKLOG.md) as its own service, with versioned human-centered policy, evidence contract and report API. Qwen3-8B (first baseline) via llama.cpp, optional AnythingLLM, Docker Compose with CPU-first iMac and later validated server profile. Model/retrieval tools can change. NextAI provides interchangeable model access to both NextDeveloper and NextHuman; avoid shared review identities and approval credentials. NextHuman does not direct production or approve its own assessment; it independently reviews the purpose, rights, accessibility, human benefit/harms, evidence and uncertainty of work/processes, initiates correction/escalation, and is not merely another developer worker. Apply the separate 24-case benchmark and acceptance gates; model consensus is not evidence of benefit. Human decisions remain authoritative.

## Phase C — human-value and outcome modules

- [NextContribution](../NextContribution/README.md): evidence of human effort, work, tangible contribution, AI assistance and attribution, with independent verification/correction. Capture stable evidence references from phase A but do not score or operate a ledger in the factory core.
- [NextResult](../NextResult/README.md): baseline, expected vs observed vs independently verified human benefit, harms/distribution and uncertainty, with affected people's participation and correction.
- NextHuman independently checks the human-centeredness of **both** the contribution process and its outputs, and the outcome/impact evaluation process and conclusions, along with factory work. It may receive scoped evidence references from those modules and produce separate revision-linked recommendations; it does not own their authoritative records, replace NextContribution attribution or NextResult empirical measurement, or decide rights-sensitive claims itself. NextAudit/NextSecurity verify independent evidence; NextCouncil and NextApproval preserve qualified human review and decisions. No circular runtime dependencies, self-review or aggregation that hides serious rights violations.
- Keep other NextLife module plans independent and integrate incremental scoped contracts with NextID/NextRole, NextLog, NextTask, NextApproval, NextProject as they become operational. No need to build them all before the minimum factory.

## Contract seam from phase A

Record stable request/task/project IDs, revision, purpose and expected benefit criteria, role/actor/assignment, declared human and AI work segments, test/verification evidence references, decision, timestamps and limitations; minimize personal data. Publish versioned task/result/evidence and review-request/response interfaces with mock implementations; future NextHuman, NextContribution and NextResult consumers can attach through scoped adapters without rewriting orchestration. A missing future integration is explicit unavailable/deferred, not a fabricated positive evaluation. Use an independent human and deterministic checks for required gates meanwhile.

## Next action and status

- **2026-12-01 Phase A software factory pilot & NextLife integration (in review):** Following founder authorization for Phase A implementation and integration under `https://nextlife.harran.edu.tr/nextdeveloper/`:
  - [NextDeveloper PR #10](https://github.com/human-centered-computing/nextdeveloper/pull/10) (`14abbce1c19c53eaa698639e534e2f1b0eaddb14`) implements the zero-dependency Java 21 ND-01 core (12/12 acceptance tests), Spring Boot 3.4.5 + PostgreSQL 17 persistent workflow service (ND-02/ND-03 with Flyway V1+V2, NextID OIDC JWT, optional NextLog forwarding), autonomous isolated-Git workspace pipeline with real shell test execution, exact-commit security snapshot scanning, and bounded correction loop halting at `INDEPENDENT_REVIEW`, 5 AI provider adapters (`mock-codex`, `mock-gemini`, plus fail-closed configurable `local-llm`, `openai-codex`, `google-gemini`), explicit Phase A contract seams (`NextHuman: UNAVAILABLE_DEFERRED`, `NextContribution: LOCAL_MOCK_NOT_BLOCKCHAIN`, `NextRoadmap: MOCK_READ_ONLY_REFERENCE`), and a 4-language 4-tab NextLife factory UI.
  - [NextConfig PR #7](https://github.com/human-centered-computing/nextconfig/pull/7) (`f865b1a5e51b5552c8acf510cae39bf1aa0caf9b`) integrates `NextDeveloper` under `https://nextlife.harran.edu.tr/nextdeveloper/` via Harran NextLife gateway (`nextlife.conf`), `module-catalog.json`, `NextID` PKCE client `nextdeveloper-web`, and pinned `sources.lock.json`.
  - Verified locally (`mvn -B test`: 16/16 passing), via Docker Compose (`./scripts/docker-smoke-test.sh` including restart recovery and hardened non-root autonomous pipeline run), via live Harran NextLife TLS gateway + `hcc-module-registry` Docker verification, and via `repository_guard.py` (`findings: []` on both repositories).
- **Remaining before Gate FA:** Independent human review and merge of PR #10 and NextConfig PR #7, operator-supplied live/local AI credentials and GitHub PR adapter authorization (A3), live local NextID PKCE login check, and an isolated synthetic native product PR pilot (A4). Phase B (`NextHuman`) remains conditional on Gate FA. No live credentials, product repository writes, or production deployment are authorized.



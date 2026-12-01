# ND-01 — Java task and role pilot

- **Project:** NextDeveloper
- **Status:** Pilot and NextLife `/nextdeveloper/` integration implemented in [NextDeveloper PR #10](https://github.com/human-centered-computing/nextdeveloper/pull/10) (`14abbce1c19c53eaa698639e534e2f1b0eaddb14`) and [NextConfig PR #7](https://github.com/human-centered-computing/nextconfig/pull/7) (`f865b1a5e51b5552c8acf510cae39bf1aa0caf9b`); awaiting independent review and human merge decision.
- **Decision date:** 2026-12-01 — founder authorized Phase A1 + A2 + A3-mock local synthetic Docker pilot implementation (no live credentials or deployment).
- **Accountable decision owner:** human maintainer; implementation and independent reviewer assignments are to be confirmed.
- **Implementation repository:** [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper)
- **Related plans:** [NextDeveloper roadmap](README.md), [NextContribution](../NextContribution/README.md), [NextAI](../NextAI/README.md), [NextAudit](../NextAudit/README.md).
- **Design baseline:** [Task and authorization contract](https://github.com/human-centered-computing/nextdeveloper/blob/main/core/TASK-ROLE-CONTRACT.md), [architecture](https://github.com/human-centered-computing/nextdeveloper/blob/main/docs/ARCHITECTURE.md), [security limitations](https://github.com/human-centered-computing/nextdeveloper/blob/main/security/CONTROL-STATUS.md).

## What are we building, and why?

NextDeveloper will coordinate an authorized development task from a human-approved brief to independently reviewed work and an explicit human decision. The first implementation should test these rules in a small Java domain prototype, not build the full software factory. This separates the essential rules from choices about a database, web framework, model provider and Git host. A product such as NextCode must not require NextDeveloper at runtime.

Example: a synthetic request to add a feature to NextCode is assigned to a human, AI or a combination. A different authorized actor checks the exact proposed revision; the human approver accepts or requests changes. The factory captures evidence references for NextContribution. Neither code nor evidence is sent to an actual product or blockchain during the pilot.

## Proposed scope and prerequisites

- Use Java 21 as the first toolchain candidate; record the actual toolchain and reproducible compile/test commands. The current preparation observed Java 21 and its compiler module, but no Maven, standalone javac command or Docker; recheck the target environment at implementation time. External dependencies are unnecessary for the first pilot; Spring Boot, persistence and orchestration follow in ND-02 after review.
- Use synthetic identities, projects, revisions and evidence only. Confirm scope and authorized roles before implementation. Store all real implementation in a separate reviewed PR in NextDeveloper, not NextRoadmap.
- Define stable task/project/actor/assignment/artifact/revision/evidence/decision identifiers. A human and an AI workload are distinct principals; hybrid is a collaboration with named participants, not a shared identity. Roles describe responsibilities rather than AI providers.
- Capture the task purpose, benefit hypothesis, acceptance criteria/version, scope, time/budget, classification, policy revision, accountable human, assignments and scoped permission expiry.
- Model explicit workflow states: proposed, scoped, assigned, in progress, submitted, independent review, human approved, delivered; blocked, changes requested, cancelled. Delivery in this pilot is a simulated domain state only.
- Keep artifact revisions immutable in the domain view; a material revision change invalidates review and approval for the old revision. Preserve decision/evidence history, reject duplicates, and deny out-of-scope transitions by default.
- No authentication server, real provider, database, GitHub write credentials, actual publication, Docker deployment or blockchain. In-memory events are not a persistent audit log and modeled permission checks do not establish runtime enforcement. These are later plans.

## Implementation sequence (not started)

| Step | Work | Why | Evidence to retain |
|---|---|---|---|
| 1 | Confirm requirements and toolchain; define stable IDs, actor/role and permission model | Keep scope and provider boundaries explicit | Approved plan revision, toolchain and examples |
| 2 | Define task, assignment and state transitions | Represent the same workflow for human and AI actors | State diagram or transition table, domain tests |
| 3 | Implement independent checks and human decision rules in domain core | Prevent self-approval, AI release and stale approvals | Positive and negative test reports |
| 4 | Record synthetic contribution evidence and reviewer decisions | Separate contributor attribution from uploader and AI assistance | Example evidence records and replay tests |
| 5 | Independently review the exact changes | Verify results without allowing the author to approve their own work | Review reference, exact commit, known limitations |
| 6 | Record actual results in this plan and determine whether ND-02 can begin | Keep planning, evidence and operational capability distinct | Human decision and updated roadmap |

## Acceptance tests

Run all checks on synthetic data with documented commands. An independent reviewer must inspect actual results, not only a generated report.

| ID | Scenario | Expected result |
|---|---|---|
| ND-01-T01 | Human-only assignment | Authorized workflow succeeds; actual human contributor is retained |
| ND-01-T02 | AI-only execution assignment | AI can submit evidence within scope; cannot approve or release |
| ND-01-T03 | Hybrid assignment with distinct human and AI principals | Both participants and declared work segments remain identifiable |
| ND-01-T04 | Wrong project, expired assignment or unauthorized action | Request denied; state and prior evidence unchanged |
| ND-01-T05 | Author tries to review or approve own output | Rejected, including attempts by an actor with multiple roles |
| ND-01-T06 | Required independent reviewer or check unavailable | Blocked/pending; cannot deliver |
| ND-01-T07 | Independent check fails | Correction required; no approval or delivery |
| ND-01-T08 | Approved artifact revision changes | Previous approval does not authorize the new revision |
| ND-01-T09 | Independent evidence passes and eligible human approves | Exact revision may reach simulated delivered state |
| ND-01-T10 | Replay of same evidence event/decision | No duplicate evidence credit or state advancement; conflicting replay denied |
| ND-01-T11 | Human stops or rejects execution | Controlled blocked/cancelled state and reason retained |
| ND-01-T12 | Uploader differs from actual contributor | Both identities remain distinct; an AI suggestion is not human authorship proof |

The pilot passes only if these checks pass, the implementation's exact revision and commands can be reproduced, and independent review plus subsequent human authorization are recorded. The intended human benefit is a more understandable, accountable workflow; actual benefit must later be evaluated with NextResult. No benchmark or benefit claim is made here.

## Results and next step

- **2026-12-01 pilot & NextLife integration (PRs in review):** Founder authorized Phase A1 + A2 + A3-mock local pilot implementation, autonomous software factory pipeline, and NextLife subpath integration under `https://nextlife.harran.edu.tr/nextdeveloper/`.
  - Implementation: [NextDeveloper PR #10](https://github.com/human-centered-computing/nextdeveloper/pull/10) at exact commit `14abbce1c19c53eaa698639e534e2f1b0eaddb14` (`core/` zero-dependency Java 21 ND-01 domain core + `service/` Spring Boot 3.4.5 + PostgreSQL 17 ND-02/03/04 service with Flyway V1+V2, NextID OIDC JWT support, optional NextLog forwarding, autonomous isolated-Git workspace pipeline with bounded correction loop and exact-commit security scanner, mock + configurable local/cloud AI provider adapters + `ui/` 4-language 4-tab NextLife factory UI).
  - Harran NextLife deployment & gateway integration: [NextConfig PR #7](https://github.com/human-centered-computing/nextconfig/pull/7) at exact commit `f865b1a5e51b5552c8acf510cae39bf1aa0caf9b` (`nextlife.conf` `/nextdeveloper/` reverse proxy, `module-catalog.json` registration, `NextID` PKCE client `nextdeveloper-web` + `nextdeveloper.view`/`NEXTDEVELOPER_ADMIN` roles, pinned `sources.lock.json`).
- **Observed toolchain:** OpenJDK `21.0.13.0.3`, Apache Maven `3.9.15`, Docker `29.10.0`, Docker Compose `v5.8.0`.
- **Actual checks executed on `14abbce1c19c53eaa698639e534e2f1b0eaddb14` / `f865b1a5e51b5552c8acf510cae39bf1aa0caf9b`:**
  - Pure JDK 21 zero-dependency core compilation (`javac --release 21` on `core/src/main/java`) — **passed**.
  - `mvn -B test` — **passed** (`Nd01AcceptanceTests`: 12/12 passing for `ND-01-T01` through `ND-01-T12`; `PhaseAServiceIntegrationTests`: 4/4 passing, including `autonomousPipelineWithBoundedCorrectionLoop` verifying pre-scope fail-closed `422`, 2-round isolated Git self-correction, halt at `INDEPENDENT_REVIEW`, and unconfigured live provider fail-closed `422`).
  - `docker compose up -d --build && ./scripts/docker-smoke-test.sh` — **passed** (PostgreSQL 17 Flyway V1+V2 persistence, container restart recovery, 401/403/422 fail-closed checks, dual mock AI adapters, idempotent replay deduplication, `GET /api/v1/roles` returning 12 canonical roles, autonomous 2-round isolated Git pipeline inside hardened `read_only`/`cap_drop: ALL` container, `NextHuman: UNAVAILABLE_DEFERRED` disclosure).
  - Live NextLife TLS Gateway (`hcc/harran-gateway`) + `hcc-module-registry` Docker verification — **passed** (`/nextdeveloper` -> `301 /nextdeveloper/`, 4-tab multilingual UI + i18n assets, `/nextdeveloper/api/v1/roles`, `/nextdeveloper/api/v1/integrations/status`, end-to-end autonomous pipeline run through TLS proxy, and `/api/modules` discovering `nextdeveloper`).
  - `python3 -m unittest discover -s tests -p test_repository_guard.py` (9/9 passed) and `repository_guard.py` on both `14abbce1c19c53eaa698639e534e2f1b0eaddb14` and `f865b1a5e51b5552c8acf510cae39bf1aa0caf9b` (`status: passed`, `findings: []`).
- **Remaining gates & limitations:** PR #10 and NextConfig PR #7 await independent human review and merge decisions; live cloud/local AI providers require operator-supplied runtime env vars and fail closed when unconfigured; live Keycloak PKCE login flow requires operator verification against their local NextID instance; `NextHuman` remains `UNAVAILABLE_DEFERRED`; `NextContribution` remains `LOCAL_MOCK_NOT_BLOCKCHAIN`; `DELIVERED` is simulated only; no product repository writes, live credentials, or production deployment are authorized. No human benefit claim is made here.



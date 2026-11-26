# ND-01 — Java task and role pilot

- **Project:** NextDeveloper
- **Status:** Deferred (planning complete; implementation not authorized)
- **Decision date:** 2026-11-26 — remain in planning; no code development or installation.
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

- Preparation only: Java availability inspected; no new implementation, test execution, deployment or spending carried out.
- Remaining decisions: detailed domain model, exact tools, independent review identity and runtime security controls.
- Implementation, Spring Boot, persistent workflow, real AI adapters and contribution/blockchain services stay deferred until separately authorized. Updating or merging this plan does not authorize any of them.

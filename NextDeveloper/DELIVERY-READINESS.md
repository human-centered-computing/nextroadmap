# NextDeveloper — delivery readiness supplement

**Status:** Proposed / deferred. Planning only.  
**Related plans:** [ND-01 through ND-10](README.md), [shared foundation gaps](../NextLife-Framework/README.md).

This supplement expands the already documented milestones, not the Java pilot scope. All development and installation await separate authorization.

## ND-03 — Independent trust and security gates

- Define actual human/workload authentication, narrowly scoped expiring grants and separation of author, reviewer, trusted check runner and release decision (see [NextID](../NextID/README.md), [NextRole](../NextRole/README.md), [NextApproval](../NextApproval/README.md)).
- Current private GitHub advisory check is not enforced branch protection. Until validated alternative enforcement, agent workspaces must not hold independent repository-write, privileged or deployment credentials. Plan a human-controlled integration broker, isolated workers and trusted policy checkout.
- Specify approved policy revision, exact candidate SHA, reproducible build, dependency provenance, review of licenses/SBOM, secrets/history scan, test/quality evidence, prompt-injection and untrusted upstream handling, no production secrets. Candidate cannot modify trusted gate or status identity.
- **Acceptance:** Demonstrate denied unauthorized writes, self-approval, expired grants, failed/missing checks and stale approval; independent reviewer and human release authority verified. Comprehensive scans and recovery independently tested before publication. No paid plan or public visibility change.

## ND-04 / ND-07 — Understandable human developer experience

- Define an operator/developer workspace before UI work: human task intake, assignment, provider configuration (references only), scope and budget limits, status, visible explanations of what/why/results, review evidence, human pause/reject, remediation, and accessible contribution/appeal access. Use distinct product-specific design, localization and user research.
- Define human onboarding, mentoring and safe contribution training; no surveillance/activity ranking. AI assistance is declared accurately and may be overridden by people.
- **Acceptance:** In a later synthetic walkthrough a human can identify task, rationale, status, limits, artifacts and independent reviewer, understand an error and decline or request revision. Keyboard/accessibility checks and user comprehension; no real provider credentials until approved.

## ND-08 — Evidence, oversight and outcomes

- Agree portable evidence schema with NextContribution; preserve contributor/uploader/AI differences. Link NextAudit review and NextResult actual benefits, under privacy constraints.
- Incorporate [NextVoice](../NextVoice/README.md) and [NextVote](../NextVote/README.md) evidence through authorized, distinct individual/group/voting processes. Council proposal remains in open planning review; do not assume authority or force a release gate before separate approval and implementation.
- **Acceptance:** Replayed/forged claim is rejected, independent review and correction preserved, data minimization tested; no inference of human benefit from completion, ledger or AI scores.

## ND-09 / ND-10 — Operational continuity and release

- Plan reviewed installation on local workstation/server only after approval, dependency cache, backups and restore, Git and metadata synchronization, isolation, and recovery objectives ([NextStorage](../NextStorage/README.md), [NextIntegration](../NextIntegration/README.md)).
- Specify service monitoring/logging, failure escalation, restore drills, vulnerability disclosure and incident response, credential rotation, versioned dependency/API updates, rollback and migration. Maintain owner/reviewer coverage, limitations, costs and open-source release review. Keep products runtime-independent.
- **Acceptance:** Tested restart/restore, offline build, conflict-safe synchronization, controlled rollback, alert and human escalation; privacy/licensing/reproducibility and independent review for exact release revision. Availability and measured benefit remain separate. No actual Docker, blockchain or agent setup.

## Current result

The supplement is a plan, not implementation or executed test evidence. Human maintainers must review sequencing, assign owners and approve each milestone separately.

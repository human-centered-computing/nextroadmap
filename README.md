# NextRoadmap

**Shared, independent planning workspace for Human-Centered Computing (HCC).**

English is the canonical language for all plans, technical requirements, milestones and decisions.

NextRoadmap organizes what we intend to do and why. Each HCC project has its own directory here; implementation, source code, tests, releases and operational ownership stay in the relevant project's independent repository. NextProject manages authorized project execution, NextDeveloper coordinates software delivery, NextContribution verifies attribution, NextAudit audits evidence, and NextResult evaluates real human benefit. NextRoadmap does not replace any of those systems and is not a runtime dependency.

## Project plans

| Project | Plan |
|---|---|
| NextDeveloper | [Software factory implementation and outstanding work](NextDeveloper/README.md) |
| NextCode | [Source and revision management](NextCode/README.md) |
| NextAI | [Provider-independent AI integration](NextAI/README.md) |
| NextProject | [Project execution and lifecycle](NextProject/README.md) |
| NextContribution | [Contribution verification and blockchain](NextContribution/README.md) |
| NextAudit | [Independent verification](NextAudit/README.md) |
| NextResult | [Human-benefit evaluation](NextResult/README.md) |
| Human-Centered Review Council | [Independent governance and human-benefit oversight (planned)](Human-Centered-Review-Council/README.md) |
| NextCouncil | [Digital review and decision workflow (proposed)](NextCouncil/README.md) |

## Planning workflow

1. Record the problem, intended benefit, responsible project, dependencies, scope and non-goals in its own directory using the [plan template](templates/PLAN.md).
2. Review alternatives, risks and measurable acceptance criteria. Use a stable plan ID and record decisions and revisions.
3. A human maintainer authorizes implementation separately; a plan or a merged planning document does not automatically authorize code changes, deployment, expenditure, visibility changes or release.
4. Link implementation work (issues, PRs, tested artifact revisions) from the relevant project repository. Record outcomes and limitations; never mark an item complete from documentation alone.
5. Reassess actual impact and revise with evidence. Maintain historical decisions; no silent overwriting of approved scope.

Status vocabulary: **Proposed**, **Planned**, **Authorized**, **In progress**, **Blocked**, **Verified**, **Deferred**. Use **Verified** only for the specifically tested or reviewed deliverable; a merged architecture document is not a working service. Record blockers and next steps. No credentials, private evidence, personal data or undisclosed vulnerabilities belong in this workspace. Access to private plans is restricted pending review.

Follow [HCC policies](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md), [AI governance](https://github.com/human-centered-computing/.github/blob/main/AI-GOVERNANCE.md), [contribution standards](https://github.com/human-centered-computing/.github/blob/main/CONTRIBUTION-STANDARDS.md), and the project-specific licenses. The initial repository is private; publication and content licensing need appropriate review. The repository uses the organization default AGPL-3.0 license for its own material, subject to applicable third-party and document-specific terms.

## Shared foundation and readiness plans

The following plans are additional proposed prerequisites for the software factory and human-centered oversight. They do not authorize implementation.

| Project | Plan |
|---|---|
| NextLife-Framework | [Foundation plan](NextLife-Framework/README.md) |
| NextID | [Foundation plan](NextID/README.md) |
| NextRole | [Foundation plan](NextRole/README.md) |
| NextApproval | [Foundation plan](NextApproval/README.md) |
| NextTask | [Foundation plan](NextTask/README.md) |
| NextFlow | [Foundation plan](NextFlow/README.md) |
| NextIntegration | [Foundation plan](NextIntegration/README.md) |
| NextStorage | [Foundation plan](NextStorage/README.md) |
| NextLog | [Foundation plan](NextLog/README.md) |
| NextMonitor | [Foundation plan](NextMonitor/README.md) |
| NextVoice | [Foundation plan](NextVoice/README.md) |
| NextVote | [Foundation plan](NextVote/README.md) |

See [NextDeveloper delivery readiness](NextDeveloper/DELIVERY-READINESS.md) for cross-cutting security, human developer experience, evidence, operational continuity and release requirements.

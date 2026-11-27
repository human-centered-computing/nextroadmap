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

## Project-specific analysis register (2026-11-27)

Analysis is maintained **separately in each project directory**, following the planning template and existing HCC rules. The following register is navigation only, not a combined project analysis. All findings and candidate choices are proposals, not implementation authorization. Keep NextRoadmap private. See the [Core–product adaptation reference](NextLife-Framework/CORE-PRODUCT-ANALYSIS.md), based on the observed NextID upstream/Core/product separation.

### Organization and independent projects

- [Human-Centered-Computing](Human-Centered-Computing/ANALYSIS.md)
- [NextRoadmap](NextRoadmap/ANALYSIS.md)
- [Human-Centered-Review-Council](Human-Centered-Review-Council/ANALYSIS.md)
- [NextCouncil](NextCouncil/ANALYSIS.md)
- [Tapetum-Framework](Tapetum-Framework/ANALYSIS.md)
- [Tapetum-Sentinel](Tapetum-Sentinel/ANALYSIS.md)
- [Human-Centered-Universe](Human-Centered-Universe/ANALYSIS.md)
- [PII-Shield](PII-Shield/ANALYSIS.md)
- [NextLife-Framework](NextLife-Framework/ANALYSIS.md)

### NextLife workspaces (31)

- [NextID](NextID/ANALYSIS.md) — NextRole, NextOrg, NextPerson, NextLog
- [NextRole](NextRole/ANALYSIS.md) — NextID, NextApproval, NextAudit
- [NextApproval](NextApproval/ANALYSIS.md) — NextID, NextRole, NextFlow, NextLog
- [NextTask](NextTask/ANALYSIS.md) — NextID, NextRole, NextVoice, NextProject
- [NextFlow](NextFlow/ANALYSIS.md) — NextApproval, NextTask, NextIntegration
- [NextIntegration](NextIntegration/ANALYSIS.md) — NextID, NextRole, NextLog
- [NextStorage](NextStorage/ANALYSIS.md) — NextID, NextRole, NextArchive
- [NextLog](NextLog/ANALYSIS.md) — NextID, NextRole, NextMonitor, NextAudit
- [NextMonitor](NextMonitor/ANALYSIS.md) — NextLog, NextIntegration
- [NextAI](NextAI/ANALYSIS.md) — NextID, NextRole, NextAudit, NextDeveloper
- [NextDeveloper](NextDeveloper/ANALYSIS.md) — NextCode, NextAI, NextProject, NextContribution, NextAudit, NextResult
- [NextCode](NextCode/ANALYSIS.md) — NextDeveloper, NextID, NextRole
- [NextContribution](NextContribution/ANALYSIS.md) — NextDeveloper, NextCode, NextAudit, NextResult, NextID
- [NextAudit](NextAudit/ANALYSIS.md) — NextContribution, NextResult, NextLog, NextID, NextRole
- [NextResult](NextResult/ANALYSIS.md) — NextVoice, NextVote, NextProject, NextAudit
- [NextProject](NextProject/ANALYSIS.md) — NextVoice, NextTask, NextApproval, NextResult
- [NextVoice](NextVoice/ANALYSIS.md) — NextForm, NextTask, NextProject, NextResult
- [NextVote](NextVote/ANALYSIS.md) — NextID, NextRole, NextResult, NextForm
- [NextAgora](NextAgora/ANALYSIS.md) — Human-Centered-Universe, NextKnowledge, NextContribution
- [NextDocs](NextDocs/ANALYSIS.md) — NextStorage, NextSearch, NextApproval, NextArchive
- [NextForm](NextForm/ANALYSIS.md) — NextID, NextData, NextVoice, NextVote
- [NextArchive](NextArchive/ANALYSIS.md) — NextDocs, NextStorage, NextSearch, NextAudit
- [NextData](NextData/ANALYSIS.md) — NextIntegration, NextRole, NextAudit
- [NextKnowledge](NextKnowledge/ANALYSIS.md) — NextSearch, NextDocs, NextAI
- [NextMessage](NextMessage/ANALYSIS.md) — NextID, NextRole, NextOrg, NextNotify
- [NextNotify](NextNotify/ANALYSIS.md) — NextIntegration, NextMessage, NextID
- [NextOrg](NextOrg/ANALYSIS.md) — NextID, NextRole, NextPerson
- [NextPerson](NextPerson/ANALYSIS.md) — NextID, NextOrg, NextRole
- [NextReport](NextReport/ANALYSIS.md) — NextView, NextData, NextResult, NextAudit
- [NextSearch](NextSearch/ANALYSIS.md) — NextDocs, NextStorage, NextData, NextRole
- [NextView](NextView/ANALYSIS.md) — NextRole, NextData, NextReport, NextResult

All project candidates require exact version/license and independent evaluation. The original per-project roadmaps remain authoritative for approved milestones; analysis supplements them and does not silently overwrite any decision.

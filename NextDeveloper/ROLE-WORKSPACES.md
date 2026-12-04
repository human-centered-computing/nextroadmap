# NextDeveloper role-to-workspace mapping
- Plan ID: ND-A03
- Status: reviewed documentation architecture; no deployed service or runtime integration implied, 2026-11-27.
- Current roles: [NextDeveloper role table](https://github.com/human-centered-computing/nextdeveloper#roles-and-workspaces).

| Role | Canonical workspace | Responsibility |
|---|---|---|
| Orchestrator | [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) | Task assignment, coordination, escalation |
| Analyst | [NextRoadmap](https://github.com/human-centered-computing/nextroadmap) | Canonical project analysis and planning |
| Human-Centered Transformation Architect | [Next Human-Centered Transformation Architect](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect) | Human needs, participatory transformation, rights and outcome criteria |
| Architect | [NextArchitecture](https://github.com/human-centered-computing/nextarchitecture) | Technical ADRs, contracts and boundaries |
| UX/UI designer | [NextDesign](https://github.com/human-centered-computing/nextdesign) | Original product UX/UI and accessibility |
| Developer | [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) · [NextCode](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCode) | Delivery coordination; source code stays in product repositories |
| Open-source specialist | [NextOpenSource](https://github.com/human-centered-computing/nextopensource) | Upstream/Core selection, license and adaptation evidence |
| Test specialist | [NextSecurity](https://github.com/human-centered-computing/nextsecurity) | Independent test and quality evidence |
| Security specialist | [NextSecurity](https://github.com/human-centered-computing/nextsecurity) | Threat modeling, security evidence and remediation |
| Auditor | [NextAudit](https://github.com/human-centered-computing/nextroadmap/tree/main/NextAudit) | Independent evidence review; no self-approval |
| DevOps | [NextDevOps](https://github.com/human-centered-computing/nextdevops) | Build, release readiness, rollback and operational continuity |
| Human approver | [NextApproval](https://github.com/human-centered-computing/nextroadmap/tree/main/NextApproval) | Authorized human-only decision; independent review required |

The dedicated specialist repositories, including [Next Human-Centered Transformation Architect](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect), and NextSecurity are provisioned as private founding documentation workspaces. NextRoadmap is the canonical analysis/planning workspace; keep analysis in its own project directory. NextDeveloper assigns work and links exact specialist records; each workspace uses one directory per canonical project ID. Product source stays in independently owned product repositories. HCTA records detailed transformation work in [Next Human-Centered Transformation Architect](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect) and provides reviewed findings and exact revisions to the Analyst for the canonical NextRoadmap project analysis. HCTA connects NextVoice, NextVote, NextProject, NextResult and independent NextAudit review. NextAudit and NextApproval remain planned module integrations. Test and security share NextSecurity, not NextTest. Human-only approval and independent review remain mandatory; documentation does not authorize implementation, deployment or new permissions.

## Project-driven execution order

The responsibility table above is not an execution order. [ND-P02](PROJECT-DRIVEN-FACTORY.md#4-twelve-role-stages-beginning-with-analysis) proposes the explicit twelve-stage sequence with ORCHESTRATOR first and ANALYST as the first specialist at step 2, aligned with the concurrently merged founder-approved system analysis. The Orchestrator coordinates throughout; NextCouncil remains the gate inside step 3. This order is a design contract, not proof of a live twelve-role pipeline.

## Project-first specialist workspace and Designer view

In NextDeveloper, first select the authorized NextProject project (and relevant work package if more than one applies), then select the specialist role. Load a project-and-role workspace immediately without asking the user to enter the context again. Role selection is navigation, not assignment, an approval, or authorization to start a blocked stage. Apply the same pattern to each role using its own source mapping and access rules.

For **Designer (UX/UI Designer)**, bring together prior design analyses and briefings, mockups/prototypes and design revisions from NextDesign; the relevant requirements and analysis from NextRoadmap; and linked decisions, architecture constraints, open issues, and authorized feedback or evidence where they exist. Show the latest approved design prominently and retain drafts and previous versions with clear labels, dates and source links. Order latest work first, and use the stable institution/project/work-package and role identifiers to avoid pulling records with similar names from other projects. This is a unified view of existing sources, not a second copy; do not pull hidden data, unrelated projects, or mark unavailable sources as having no records. Users without a design-write grant may only see authorized records.

Acceptance: select a project, then Designer; see its prior designs, analysis, linked information and review statuses without extra selection. Switch projects or roles and clear stale results before loading the new context. Verify access denial, no-design-yet and source-unavailable states independently. Choosing the role does not start design work or skip existing gates.

## People and contribution panel for the selected role

In the selected NextProject project and NextDeveloper role workspace (including Designer), show the authorized roster for that project and role. Read project membership and dated role assignments from the authoritative project/workflow records; use NextID for permitted display names and NextRole for access. Distinguish current and former assignees. A contributor who was never assigned may appear in linked contribution evidence, but must not be shown as a role assignee. Role selection itself does not assign anyone.

Selecting a person opens their permitted project-and-role-specific NextContribution records: work period, task/work-package reference, contribution type, related design, document, review or other deliverable, validation status and permitted evidence links where available. Keep work records separate from person ratings, preserve the original actor and role at time of contribution, and distinguish human work from AI-assisted or AI-authored activity. No wider person profile, another project's work, restricted notes or unapproved time details become visible merely because the roster is visible. Show whether data is unavailable rather than implying no contribution. These are views of source records, not duplicate entries.

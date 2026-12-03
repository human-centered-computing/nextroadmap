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

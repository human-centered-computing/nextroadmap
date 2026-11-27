# NextDeveloper role-to-workspace mapping
- Plan ID: ND-A03
- Status: Proposed / analysis only, 2026-11-27; no independent workspace is represented as deployed or provisioned by this file.
- Source: [existing roles](https://github.com/human-centered-computing/nextdeveloper/blob/main/agents/README.md).

| Role | Canonical responsibility / workspace |
|---|---|
| Orchestrator | NextDeveloper: coordinate scoped tasks and handoffs |
| Analyst (human, AI, hybrid) | NextRoadmap: read and update project analysis under the project directory |
| Human-Centered Transformation Architect | Proposed additional NextDeveloper role: identify human needs, alternatives and transformation outcomes; connect NextRoadmap to NextVoice, NextProject, NextResult and NextAudit; not a technical architect or a substitute for human authorization |
| Architect | Technical architecture, ADR and contracts; separate architecture workspace is a candidate to be reviewed |
| UX/UI designer | Human-centered design and accessibility; separate design workspace is a candidate to be reviewed |
| Open-source specialist | Upstream/Core provenance, licensing and adaptation; separate reusable workspace is a candidate to be reviewed |
| Developer | NextDeveloper coordination and NextCode/products' independent repositories; source and implementation stay with the product |
| Test specialist and Security specialist | **NextSecurity**, one proposed independent HCC project for functional, performance, regression, security and other verification work. No separate NextTest project. Each project receives its own directory with test/security evidence, safeguards and remediation. |
| Auditor | NextAudit: independent evidence review, not execution or self-approval |
| DevOps | Release preparation, reliability and environment operations; separate operational workspace candidate, coordinate with NextMonitor and NextLog |
| Human approver | Authorized human decisions, linked NextApproval records where appropriate |

NextSecurity is an independent proposed project, not a NextRoadmap submodule. Its analysis belongs in [NextSecurity](../NextSecurity/ANALYSIS.md), while eventual test and security work records belong to its independent repository. NextRoadmap retains canonical analysis and planning only. Distinct roles can share one workspace when scope coheres; no duplicate role-specific product or service without human-approved need. Candidate names and additional independent projects remain under discussion. No source changes, launch, deployment or enforcement implied.

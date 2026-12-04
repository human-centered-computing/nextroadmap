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

## Role roster and links to NextContribution

In the selected project and role workspace, show the authorized roster of current and former assignees from project/workflow assignment records, using NextID display identity and NextRole permissions. Role selection does not assign anyone; contribution alone does not create an assignment.

NextDeveloper automatically submits a contribution event for an attributable, eligible recorded work action (for example, saving a substantive analysis revision), not for simply viewing or clicking. Bind it to institution, project, person/actor, role at the time, action and exact output revision; use a stable event ID to avoid duplicate records on retries. NextContribution owns and displays the record. NextDeveloper displays only a “View contributions” link alongside authorized roster entries, not contribution rows, counts, ratings or summaries. The link opens NextContribution already scoped to the selected person, project and role. Example: Murat Delen → selected project → Analyst opens only his analysis contributions for that project. NextContribution validates permission and filters server-side; a copied or modified link does not grant access. Keep identifiable details out of the URL where possible by using an opaque authorized reference.

## Open the matching process in NextDesign

NextDeveloper keeps project → role navigation. When a design workspace is opened, deep-link to the matching authorized project/process in NextDesign, which owns the project → process interaction design. Status, context and permitted actions are described in [the NextDesign process workspace](../NextDesign/ANALYSIS.md#project--process-workspace-in-nextdesign). Do not duplicate the underlying records or embed contribution details.

## Human-Centered Transformation Architect: stage after Analyst

Keep this as the third formal NextDeveloper stage, after the Orchestrator and Analyst, and before Open-source Specialist, technical Architect and Designer. The Analyst clarifies the need, evidence and scope. The human-centered role uses the exact proposed analysis revision to examine who could benefit or be excluded, expected outcomes and harms, alternatives (including no change), and how improvement would be measured. Gather representative, authorized input where evidence is missing; return material scope or evidence gaps to the Analyst through the Orchestrator. Keep analysis facts and assumptions distinct from anticipated outcomes.

The deliverable is a reviewable human-centered assessment with an outcome baseline or plan to establish it, proposed indicators, evidence gaps and safeguards, linked to the exact source revision. Submit to the independent NextCouncil decision gate inside this stage. Approval advances the eligible package to Open-source Specialist; a correction request returns it to the relevant role, and rejection stops advancement. Early exploratory input from design, architecture or open-source specialists is allowed when it helps resolve an uncertainty, but is not a formal stage advance or authority to implement. Reopen the review if a later change materially affects the intended benefit, scope or risks.

## NextCouncil review of open-source direction

At the human-centered stage, carry forward the exact Next Analyst report's [reuse recommendation](ANALYST-INTEGRATION.md#open-source-reuse-recommendation-in-every-analysis) to NextCouncil as an explicit review item, including conditions or unknowns. The subsequent Open-source Specialist verifies concrete candidate details; this does not remove the earlier Council review of whether reuse, internal development or a hybrid is the right direction.

## Next Council Report handoff

At stage 3, an authorized human submits the **Next Council Report** for the exact analysis revision, including human-centered assessment and the Analyst's open-source direction. The Orchestrator receives the overall Council outcome and separate settled/disputed items. Route requested corrections back to the Analyst and open questions to NextAgora when appropriate; link finalized decisions to NextRoadmap. An item-level decision alone does not release the entire work package. See [the Next Council Report](../NextCouncil/ANALYSIS.md#next-council-report-and-item-level-decisions).

### Route Council corrections back to Analyst

For a Council correction request the Orchestrator explicitly reopens the Analyst stage, attaches itemized Council feedback and the reviewed revision, and blocks the next stage. The Analyst revises the affected analysis, followed by the human-centered checkpoint and a new Council submission. Advance to Open-source Specialist only after explicit Council approval of the revised report; see [the correction loop](../NextCouncil/ANALYSIS.md#correction-loop-and-approval-to-advance).

## Analyst–Council handoff during parallel research

The Analyst leads the independent research track. First the Analyst prepares and completes the initial draft (including the open-source recommendation). Mark it **draft ready**, not **analysis complete**. The Human-Centered Transformation Architect and NextHuman can contribute findings while the separate NextCouncil process independently reviews the report. The Analyst remains responsible for explanations and revisions; NextHuman findings inform, not replace, the authorized human Council decision. Record feedback and revisions on the same analysis, without creating a new project or duplicate analysis record. Existing delivery stage numbers govern handoffs only; they are not research stages. After that Council approval, mark the pre-development review checkpoint complete and hand off to Open-source Specialist; the analysis record remains open for later evidence.

## Distinguish milestone completion from analysis continuity

“Research and Preliminary Analysis” is the first completed milestone. NextHuman, Next Ethics and Council review add to the same versioned record; development, go-live and post-launch findings keep it current. Council approval completes the review gate for the current pre-development revision and authorizes the next stage under the existing workflow; it does not close or freeze the living analysis record. Material changes still require renewed review. See [the living analysis milestones](ANALYST-INTEGRATION.md#independent-research-and-analysis-workstream).

### Parallel research and delivery boundary

The research and analysis track is an independent, parallel workstream, not a step in the delivery workflow. The Council review remains a separate process; it receives a versioned report and returns feedback and decisions without owning or closing research. Development stages may supply or consume evidence, but do not start, pause, or close research merely by changing stage. The initial research report and later evidence are versions within the same ongoing NextRoadmap record, not delivery substages. The research track continues through post-launch evidence and academic article preparation until the analysis becomes a manuscript; external publication and its approvals are separate. Keep research and delivery status separate.

## NextHuman throughout research and delivery

NextHuman stays involved across the parallel research track and every delivery stage rather than closing after initial Council review or counting as a new sequential stage. In research it checks intended human benefit, affected groups and baseline evidence. In reuse, architecture, design and development it checks changes affecting accessibility, inclusion, privacy, usability and potential harm. In testing, release and operation it reviews actual evidence, remaining risks and follow-up needs, including measured outcomes from NextResult and authorized feedback. Check each stage proportionately: reuse prior findings when still valid and reassess when scope, evidence or risk changes.

Record findings against the exact project, stage and revision; route them to the responsible person and the living NextRoadmap analysis. Where a finding triggers an existing review or policy gate, surface it to the Orchestrator and the appropriate authority. NextHuman advises and flags risk; it does not replace Council approval, Next Ethics decisions, NextAudit independent verification or NextResult outcome measurement. Keep findings open until addressed or explicitly deferred with a reason.

## Council oversight throughout, supported by NextHuman

NextCouncil provides human oversight at every stage of the project, from preliminary research and analysis through reuse, architecture, design, development, verification, deployment and observed outcomes. NextHuman is the Council's human-centered AI assistant, available throughout review, not a Council member or decision maker. It can synthesize authorized evidence, flag potential benefit, harm, exclusion, accessibility and privacy issues, and point out missing or contradictory evidence. Its findings cite the exact reviewed revision, identify uncertainty, and remain distinguishable from Council decisions.

Each stage exposes its current evidence, changes and open findings to authorized Council reviewers. Provide a proportionate review for each stage without assuming a formal veto or new mandatory vote at every stage; where a gate is already required or the Council explicitly requires action under existing policy, record and enforce the human decision. The Council can request clarification or correction and records its decision independently. NextHuman never approves or rejects on the Council's behalf, acts under a scoped identity, and does not replace Next Ethics or NextAudit.

## Open-source specialist handoff

After Council review, Open-source Specialist verifies the Analyst's reuse recommendation: look first in registered NextOpenSource Core, check official upstream evidence and applicable obligations, and record exact versions, limitations and decision boundaries. Hand the reviewed evidence and constraints to the Technical Architect. Material departures return for analysis and appropriate review. See [the NextOpenSource verification workflow](../NextOpenSource/ANALYSIS.md#open-source-specialist-verify-the-approved-direction).

## Default review, conditional research and Next Core setup

For every project, the Open-source Specialist records two independent findings by default: (1) whether the product or specific outputs are appropriate for open-source release, including what must remain private; and (2) whether a suitable open-source component should be reused. Neither finding automatically authorizes public release. If none is selected, record the rationale and hand off without component setup.

When a component is selected and the applicable authorization is in place, the specialist produces a research and development report: sources and alternatives, exact upstream version/provenance, reuse versus adaptation, license obligations, configuration and tests, known limits, and reproducible setup/upgrade/rollback steps. Register or reuse the pinned component in **Next Core** (the reusable Core in NextOpenSource), set it up in an isolated Core environment and verify that it builds or runs as applicable. Record exact artifacts and test evidence, and link the report and Core revision from NextRoadmap. Reuse the existing Core entry where suitable; keep product-specific changes in the product repository. Core setup does not by itself publish a product or deploy changes to a live institution.

## Technical Architect handoff to Designer

After Open-source Specialist verification, the Technical Architect turns the exact reviewed input revisions into a versioned technical design and records it in NextArchitecture. Set module, data, access, deployment and integration boundaries and hand Designer the user flows, constraints and unresolved questions. Do not implement or self-approve. See [Technical Architect workflow](../NextArchitecture/ANALYSIS.md#technical-architect-from-verified-reuse-to-a-design-brief).

## Developer AI: assistants under human-owned roles

The named NextDeveloper role is owned by its accountable human: **Orchestrator**, **Analyst**, **Technical Architect**, and likewise across the role catalog. Do not append `-Human` or create a parallel human role. Under each role, Developer AI offers an optional assistant with an English `-AI` suffix, such as **Orchestrator-AI**, **Analyst-AI** and **Architect-AI**. The assistant is not a co-owner, a delegate with inherited authority, or a separate workflow stage. The software Orchestrator remains distinct from NextProject's Project Orchestrator.

An assistant can work within the same authorized project context, draft outputs, compare evidence and flag gaps or blockers. It authenticates separately with narrowly scoped permissions and explicit attribution. The human role holder directs the work, checks the result, owns responsibility, and submits or decides only where their existing permissions allow. Independent human review and all human-only gates remain intact. If the human is unavailable, the AI does not become the owner or approver. A human can work without AI. Use the existing NextAI registry and shared models, with separate permissions and output contracts for each assistant; do not create a separate model or deployment per role.

Start with Orchestrator-AI and Analyst-AI as assistants to the existing roles. Verify that no independent ownership or inherited authority appears in the UI or workflow and that outputs remain separately attributed. This is analysis, not live role grants or model activation.

## Developer AI uses NextAI agents through an API

Developer AI is the role-assistance experience in NextDeveloper. The actual Orchestrator-AI, Analyst-AI and later assistants are authored, tested, versioned, configured and activated in NextAI. NextDeveloper calls their authorized API, displays attributable results in the role workspace, and manages the work-package workflow and human decisions. Do not implement another agent builder, prompts runtime, provider configuration or credential store in NextDeveloper. See [the NextAI agent platform](../NextAI/ANALYSIS.md#nextai-as-the-agent-development-and-execution-platform).

## Developer: implement and hand off a testable change

The human Developer owns implementation and receives the approved work-package revision, reviewed architecture and NextDesign artifacts, accepted Core versions, and measurable acceptance criteria. **Java is the default for original application development** under the existing NextLife Java standard; reuse existing project build and coding conventions. Selected upstream open-source components may use other languages and are not rewritten merely to match this standard. Existing established frontend conventions and reviewed integration boundaries remain in place.

Work in the correct product repository via NextCode on a scoped branch. Translate the design into working code, preserve module/data boundaries, add or update developer tests and documentation, and record any assumptions or implementation limits. If an unresolved change affects scope, design, architecture or a required approval, raise it through the Orchestrator before proceeding and feed findings into the living NextRoadmap analysis. Developer AI is optional, runs via NextAI, and can suggest or prepare reviewable code/tests within that scope; the human remains accountable.

Hand off the exact commit and review link, tested acceptance criteria, reproducible local build/test results, known gaps and relevant configuration or migration notes to independent verification. NextCode manages permitted GitHub synchronization; GitHub unavailability does not stop authorized local development. Developer tests are not independent acceptance. Do not self-approve, bypass reviews, merge or deploy solely by virtue of this role.

## Developer team and technology-version notes

Show the selected project or software work package's assigned Developers in NextDeveloper, authorized per institution and project; distinguish current and former assignments, and link contributions to NextContribution rather than embedding them. Derive assignments from the approved workflow/membership record and identity from NextID, not commit author names.

Add a Technology / Versions view per module: declared version from pinned source, verified local/deployed version when evidence exists, latest stable upstream version and latest supported LTS where applicable, verification date, upstream notes, compatibility assessment, target and upgrade status. Follow new stable releases actively, prefer supported patch updates, and test before changing production pins. On 2026-12-04 the [NextDeveloper Maven build](https://github.com/human-centered-computing/nextdeveloper/blob/main/pom.xml) declares Java 21 and Spring Boot 3.4.5; [Oracle](https://www.oracle.com/java/technologies/downloads/) lists Java 27 as the latest stable major and Java 25 as latest LTS. This is a dated comparison, not workstation or deployment provenance. Java 25 LTS is the selected migration target; Java 27 is not the rollout target. Before migration, validate framework, Maven plugins, container images, existing module tests and rollback before changing a pin. Do not silently upgrade.

## Java 25 LTS is the selected target

See [NextLife ecosystem's first implementation task NL-JAVA25-01](../NextLife-Framework/ANALYSIS.md#phase-1-ecosystem-priority-java-25-lts). Keep current and target versions separate in the workspace; do not mark migration complete before runtime verification.

## Shared development standards and Test Specialist handoff

At work start, show the human Developer and Developer AI the same exact revisions of [Software Standards](../SOFTWARE-STANDARDS.md), applicable coding conventions, module technology records and approved exceptions. Both use the same repository checks for formatting, build, tests and supported dependencies; AI is not exempt. Record the versions and exceptions with each delivered change. The next formal role after Developer is **Test Specialist**, who independently checks the exact commit against acceptance criteria and reproduces relevant tests in an isolated environment. Reproducible issues return through the Orchestrator; developer evidence is input, not approval or deployment authorization.

## Test Specialist: independent verification of the delivered revision

The Orchestrator assigns the human Test Specialist after Developer. In the selected project and role workspace, provide the exact NextCode commit, the Developer's build/test evidence, the applicable standards and reviewed acceptance criteria. The human owns the independent finding. Optional Test-AI, authored in NextAI, helps derive test cases, compare expected/actual results and organize evidence; it cannot mark unexecuted tests as passed, approve a release or replace the specialist. See the [independent test plan and result contract](../NextSecurity/ANALYSIS.md#independent-test-plan-and-result-contract).

## Security Specialist handoff

The Security Specialist takes the exact independently tested candidate after Test Specialist. Review identity/authorization, institution isolation, sensitive-data handling, dependencies and release configuration; store authorized evidence in NextSecurity. Optional Security-AI supports the human specialist through NextAI. Return blockers through the Orchestrator, retest the corrected revision, and pass verified evidence to **Auditor (NextAudit)**, not directly to release. See [the Security Specialist workflow](../NextSecurity/ANALYSIS.md#security-specialist-review-the-tested-release-candidate).

## Auditor handoff to DevOps

After the Security Specialist, the Auditor in NextAudit independently verifies the evidence, approvals and policy conformance for the exact tested candidate. Combine automated consistency checks with human judgment; do not confuse logs with an audit result. The Orchestrator routes deficiencies to the responsible role. A sufficient result hands off to **DevOps (NextDevOps)** for release preparation, not automatic deployment. See [the release evidence audit](../NextAudit/ANALYSIS.md#release-workflow-auditor-verify-the-evidence-and-decisions).

## DevOps handoff to Human Approver

After a sufficient NextAudit result, DevOps prepares the exact Docker image digest, NextConfig revision, target, independent evidence, and rollback/verification plan. Submit that bundle to the **Human Approver in NextApproval**, the next formal role. The Orchestrator dispatches to NextDevOps only after approval of the exact bundle. See [release preparation versus execution](../NextDevOps/ANALYSIS.md#devops-release-preparation-versus-execution).

## Final role: Human Approver

The [Human Approver in NextApproval](../NextApproval/ANALYSIS.md#human-approver-exact-release-authorization) reviews the exact release bundle from DevOps and records the authorized human decision. A valid approval releases only that scoped action to NextDevOps through the Orchestrator; a return or rejection stops release. This is the final formal role in the delivery sequence. Operational verification, NextResult and the parallel research track continue after release.

## After release: close the delivery loop without adding a role

1. **Confirm the release and operational health.** NextDevOps records the deployed digest, institution/config version and execution result in the release record, then verifies the agreed user-path smoke checks. NextMonitor observes service health and NextLog records attributable events. On failed required checks, notify the responsible operator and apply the separately approved containment or rollback plan; do not confuse technical health with human benefit.
2. **Listen and route.** NextSupport receives operational issues; NextVoice captures experience and improvement feedback. The Orchestrator links the issue to the deployed revision and the NextProject work package. An incident follows the operational path; a verified improvement or recurring problem is proposed as a follow-up work item for review. Keep the original release/evidence intact and do not silently alter the deployed version.
3. **Evaluate outcomes.** NextResult evaluates agreed baseline, targets and observed outcomes at the project-defined intervals, including who benefited, who did not and what remains uncertain. NextHuman may assist Council review with concise, source-linked evidence; NextReport publishes only the authorized level of detail. Feed findings into the living NextRoadmap analysis, which runs in parallel and can continue toward an academic manuscript. None of these activities creates a thirteenth delivery role.

## Maintenance work re-enters the full delivery workflow

An eligible technology or open-source upgrade detected by the version check creates or updates a single NextTask maintenance item, linked to the affected module and a NextProject work package. Route to the documented module maintenance owner when one exists; otherwise use the Orchestrator assignment queue. A version observation alone does not authorize a work package or a repository modification. Once accepted, start a **new NextDeveloper run at Orchestrator → Analyst**, never jump to Developer, test or deployment. For a small eligible patch, any automatically prepared candidate branch or CI result is only evidence; it does not bypass the new run or approval.

The Analyst reads the module's current versioned NextRoadmap analysis, existing design/decisions, last reviewed and actually deployed baseline (where verified), tests and earlier risk approvals. Produce a change-focused analysis revision documenting old and proposed versions, compatibility, security/maintenance motivation, scope, acceptance criteria and rollback. Preserve prior evidence. Then follow the existing review, specialist, independent verification and human release gates for the new exact revision. A role may record why a check is not applicable if the approved workflow allows it; do not silently skip required checks. The previous release keeps running until an authorized, verified replacement is deployed. Update the inventory and close the maintenance item only when the change outcome has been verified and recorded.

# NextDeveloper Analyst ↔ NextRoadmap workspace contract
- Plan ID: ND-A02
- Status: Proposed / documentation only, 2026-11-27.
- Source: [NextDeveloper role definitions](https://github.com/human-centered-computing/nextdeveloper/blob/main/agents/README.md), [task contract](https://github.com/human-centered-computing/nextdeveloper/blob/main/core/TASK-ROLE-CONTRACT.md).
- Canonical workspace: this private NextRoadmap repository. Project-specific directory is the persistent analysis record, not an agent's private conversation.

## Scope and workflow
1. NextDeveloper orchestrator assigns the Analyst role to authorized human, AI or hybrid actor with stable task/project IDs, scope, revision, classification and access budget. Analyst reads root standards and existing project directory, related approved decisions, then authorized source repositories.
2. Analyst identifies current state, needs, alternatives, open-source/own work distinction, risks, dependencies, measurable human benefit and acceptance. Use [analysis template](../templates/ANALYSIS.md). If project directory doesn't exist and assignment authorizes it, create the directory and register its index; otherwise update the existing directory, preserving history. All analysis artifacts reside here.
3. Submit changes in a scoped branch/PR; record evidence, attribution, unknowns and decisions. Architect, UX specialist, open-source specialist, security/test specialists and human-centered transformation architect can contribute within authorized roles and link findings; separate independent review and human decision.
4. Later work receives the exact reviewed analysis revision; never assume a merged analysis authorizes implementation. NextDeveloper owns coordination, not the analysis records; products own their source.
5. Future adapter must read/write by stable project ID and exact revision, prevent out-of-scope writes and conflict overwrites, use least-privilege credentials, enforce no self-approval, and fail closed on stale revision, missing approval or unavailable workspace. No live agent/access/integration is activated here. No data egress to unapproved providers.

## Acceptance
Synthetic task locates existing project by ID, reads prior decisions, creates a scoped proposed revision without duplicate folder, links exact source and records attribution. A new authorized project can create one distinct folder. Deny cross-project writes, root modification without explicit permission, stale approval, raw sensitive evidence and automatic implementation. Independent reviewer can reproduce reasoning from recorded evidence and request correction.

## 2026-12-02 — operator-selected Analyst and combined analysis inputs

The founder described this concrete operating sequence during the role-by-role analysis discussion:

1. The operator opens NextDeveloper, selects the relevant NextProject project/candidate and chooses the Analyst role. The Orchestrator manages the authorized stage and handoffs.
2. The Analyst receives the project's permitted NextVoice feedback references and the operator's own written report, notes or natural-language description. Either source adds context; the analysis must combine them when both are supplied, preserve provenance, and distinguish reported needs, operator requirements, evidence, assumptions and conflicts. A report can also initiate analysis without feedback when authorized; do not require fabricated feedback.
3. The Analyst identifies the target application/product and opens its canonical directory in NextRoadmap. Reuse an existing application directory; create one only if genuinely new and authorized. Keep project-specific analyses, revisions and evidence links within it (separate records for distinct candidates if necessary). Do not make a duplicate top-level directory for each feedback or analysis run.
4. Produce the structured analysis documentation in that directory before implementation; preserve earlier analysis and decisions. Return a link to the exact proposed revision to NextDeveloper for review and the next stage. Analysis alone does not authorize coding, approval, spending or release.

Proposed acceptance: a synthetic project linked to multiple feedback items plus a written operator report produces one coherent, source-traceable analysis in the correct application's folder. The operator can inspect which inputs were used and correct omissions or contradictions; repeated analysis updates preserve history and reuse the directory. Reject unauthorized source access and unrelated application writes. The described workflow is a design clarification; unpublished local implementation and actual end-to-end behavior have not been verified here.

## 2026-12-02 project-ID filename extension

[ND-P02](PROJECT-DRIVEN-FACTORY.md#5-canonical-analysis-filename-and-revision) proposes the requested `<CanonicalModule>/<NextProject UUID>.md` convention within the existing canonical module directory. Preserve the module overview and previous evidence; index a single canonical project analysis. Specialist project-ID directories may remain and link the exact file/commit. Runtime publication is still to be implemented and requires validated IDs, scoped broker access and conflict-safe writes.

## 2026-12-04 — Analyst role: turn an authorized work package into a reviewable analysis

**Entry:** the [Orchestrator](ORCHESTRATOR-ROLE.md) assigns an authorized human, AI-assisted or hybrid Analyst to an exact NextProject software work-package revision. Include purpose, scope/non-goals, accountable owner, required decision gates, authorized source references and classification. Do not give the Analyst unrestricted project or repository access.

1. **Understand and corroborate.** Read existing NextRoadmap decisions and permitted product evidence; synthesize relevant NextVoice feedback, NextSupport software issues or authorized aggregate evidence without conflating them. Separate observed facts, reported experience, assumptions and proposals.
2. **Clarify before committing scope.** Record missing information, conflicting needs, risks and who can resolve them. Return an out-of-scope or materially changed need to the NextProject owner via the Orchestrator. Refer an unresolved debate to NextAgora, keep the link in NextRoadmap, and never present a debated point as approved.
3. **Produce analysis.** Record the problem, affected groups, current state and source versions, scope/non-goals, requirements, alternatives including no change, observable acceptance criteria, dependencies, risk/privacy/accessibility, expected human benefit and remaining decisions. Write to the established canonical NextRoadmap module/project location and propose changes through a scoped branch/PR, not directly to product code.
4. **Hand off for independent review.** Return the exact analysis reference, work-package version, open questions, and status (`needs clarification` or `ready for review`) to the Orchestrator. The designated human decision path, including NextCouncil where required, determines approval. A material revision triggers renewed review. No architecture selection, coding, release, scope expansion or self-approval follows automatically.

**Acceptance:** no evidence or unresolved scope produces a visible clarification request; clear work produces one versioned canonical analysis, not duplicate files; the exact links can be reviewed, rejected or corrected; revoked access and stale scope stop further work. Analysis only.

## Automatic refresh in the NextLife NextRoadmap portal

When the Analyst completes a scoped analysis and its exact revision is successfully saved in the canonical NextRoadmap record, automatically notify the NextRoadmap portal integration with the stable module ID, project ID, revision, classification and review status. Refresh the analysis section/link of the corresponding module page in NextLife without a separate manual entry. Preserve the module's purpose and prior analyses; if the scope also contains a proposed change to the module overview, present it as proposed until approved. Updates are versioned and traceable to their source.

Authorized reviewers can see a completed but unapproved revision clearly marked “Ready for review”; the approved view continues to show the last approved revision until the independent decision is recorded. Do not embed raw private evidence or expose a private document via portal caching/search. A refresh does not merge, approve, start development or release anything.

Acceptance: completing an authorized synthetic analysis updates the correct module once; a repeated or older event does not duplicate or roll back the approved view. A failed refresh preserves the last available view, retries, and shows the sync failure to a responsible operator without leaking content.

## Hybrid Analyst workspace: NextID, text and voice

1. **Open one scoped workspace.** The human signs in with NextID and opens the assigned work package in NextDeveloper. The AI assistant uses a separate, attributable NextID workload identity and the approved NextAI connection. NextRole limits both actors to the institution, work package and approved data; the AI cannot inherit the person's identity or broader rights. Recheck access for source reads and saves, and stop on revocation.
2. **Collaborate in text or voice.** The person can type, speak, listen to spoken replies or switch modes without losing the analysis context. Both modes share the same scoped working draft. The AI asks clarifying questions, compares evidence and suggests edits. Show editable text of substantive voice decisions before applying them; uncertain transcription or an ambiguous instruction prompts clarification, not a change. Confirm important names, numbers, scope and decisions in text.
3. **Update the report without a second manual entry.** Show proposed edits and their sources in the shared draft, and distinguish human instructions, AI suggestions and independently confirmed evidence. When the human confirms the edits and marks the analysis ready, save an exact new version of the canonical report; then refresh the matching NextRoadmap module page automatically under the visibility and review rules above. Repeated saves do not duplicate the report; simultaneous changes require version conflict handling. This confirmation is not formal approval.
4. **Protect the conversation.** Indicate when the microphone is active. Do not retain raw audio by default or publish raw transcripts; retain only the reviewed notes needed for the report unless a separately authorized policy applies. Keep sensitive material out of general logs and do not send it to unauthorized voice or AI services. Record identity, action and report revision in NextLog without recording the conversation there. If voice is unavailable or disallowed, text remains usable.

Acceptance: the same authorized human can start in text, continue by voice, correct a misheard term, confirm the proposed edit and see one traceable revision on the correct NextRoadmap module page. Verify isolation between institutions/work packages, audit attribution, no automatic approval, and a text fallback when voice is unavailable.

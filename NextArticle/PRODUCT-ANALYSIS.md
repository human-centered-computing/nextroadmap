# NextArticle — product and pilot analysis

**Status:** Proposed, analysis only. The [private product repository](https://github.com/human-centered-computing/nextarticle) contains a README, not an implemented application. This analysis neither authorizes live-data access nor registers the module in production.

## 1. Problem and product decision

A living project analysis captures requirements, decisions and changing evidence. It is not a manuscript: claims need academic context, reproducible evidence, a stable reviewed version and author accountability. Copying analysis into an unrelated document loses provenance and can expose source material.

Build a **small NextArticle research workspace**, not a word processor or journal submission platform. Keep NextRoadmap as the canonical research record, NextResult as the outcome evidence source, NextReport as the institutional reporting hub, and NextArticle as the owner of manuscript, citations, comments and approved research snapshots. Research remains parallel to delivery. First compare a structured template plus links against the workspace prototype; expand only if provenance and review are easier.

## 2. Workflow and roles

1. The project researcher opens a manuscript against a permitted NextProject project and chooses its type: concept/design, feasibility/pilot, or outcome evaluation. Define the question and expected contribution, related work, method, baseline or comparison, measures and limitations. Do not require or assume outcome claims for a design article.
2. The researcher selects a reviewed NextRoadmap revision, versioned artifacts and approved evidence references. A research snapshot binds these sources, the evaluation period and evidence availability. It is separate from the live analysis; later revisions prompt an explicit refresh and re-review of affected claims.
3. Authors write an editable draft and link every substantive claim to a verified reference, approved dataset/table, versioned artifact, or explicit assumption. Record unsupported or ambiguous claims as open issues. NextHuman may suggest gaps; it does not certify scientific validity.
4. Authorized internal reviewers comment on the exact draft. Track each material comment as open, addressed or explicitly deferred, with rationale. A change to evidence or substantive claims reopens the affected review, not unrelated chapters.
5. A designated human author confirms the review, authorship and any applicable ethics or data-use conditions and exports Markdown plus bibliography and a research manifest. A human chooses the venue and submits separately. Public drafts, DOI publication, collaborative rich-text editing and automatic submission stay outside the first release.

| Role | Responsibility and boundary |
| --- | --- |
| Lead author | Owns the question, contributor agreement and export decision; may not bypass independent review |
| Co-author | Edits and proposes evidence within the project; cannot open others' private records or grant access |
| Internal reviewer | Comments on the assigned revision; no approval of own manuscript as an independent reviewer |
| Data/ethics authority | Confirms scope and conditions in existing authorized decision paths; no implicit approval from being a reviewer |
| Article-AI (optional) | Via NextAI: outline, suggest edits or flag citation gaps; never invent sources, certify results, set authorship or submit |

## 3. Minimum data and interfaces

- **Manuscript:** institution/project IDs, approved authors, title/type, state, visibility and current revision.
- **Revision and research snapshot:** stable identifiers, exact source refs, data/ethics decision references, evaluation window and approval status. References include a controlled provenance link rather than a copy of restricted data.
- **Claim–evidence record:** claim text, supporting/refuting sources, verified-by, limitations and state. Preserve cited versions; a revoked source blocks a new export until replaced or explicitly resolved within policy.
- **Source reference and review item:** bibliographic metadata or scoped source/revision, verification status, reviewer decision, timestamp and resolution.
- **Module access:** NextID authenticates; NextRole scopes access by institution, project and manuscript. NextCode versions manuscript exports and reviewable files via its scoped interface; it is not a substitute for permission checks. Approved outcome views come from NextResult/NextData. NextLog records attributable actions without manuscript contents, raw evidence or secrets. NextStorage may hold authorized attachments with independently checked access and no public-by-default links.

Default to private manuscripts, synthetic fixtures in development, and de-identified or approved aggregate data for exports. Export permission and source access are checked separately. Hashes or public Git links do not make private data safe to disclose. Keep the MVP usable with no AI connection.

## 4. Technology and implementation order

Reuse the NextLife software standards when implementing: Java 25 LTS for original backend work, the shared Angular/NextDesign shell, PostgreSQL for structured workflow data and Docker for reproducible development, subject to the platform's actual approved versions. Do not add an external literature, bibliography or typesetting service until provenance, export formats, licensing and data handling are reviewed. Initial export is Markdown plus a bibliography and manifest; template-specific PDF/LaTeX and venue integration can be considered after validation.

- **Prototype:** one scoped project, one manuscript, fixed snapshot, four claim-evidence records including an unsupported claim, and an internal review/export.
- **Pilot:** NextVoice → NextVote → NextResult on a synthetic or specifically authorized case. Ask whether a reviewer can trace one approved feedback item to a decision and a measured result. If not yet measured, label the work a design/pilot study rather than asserting benefit.
- **Expand only after pilot:** add collaboration or publishing integrations based on observed friction, not feature count.

## 5. Acceptance and success

A second reviewer can independently locate the evidence for every material pilot claim, distinguish outdated or missing support, and verify that the live analysis can change without altering the frozen manuscript snapshot. A cross-institution user cannot access the manuscript or source links. Unapproved uploads do not enter export; a user without AI can complete the full workflow. Compare review time and number of unsupported claims against the structured-template baseline; record tradeoffs before committing to a wider rollout. No pilot results, deployment or publication are claimed here.

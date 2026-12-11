# NextArticle — academic manuscript workspace

Status: private [NextArticle repository](https://github.com/human-centered-computing/nextarticle) created; application remains proposed (analysis only). NextArticle helps authorized researchers turn a versioned project analysis and verified observations into a reviewable academic manuscript. It runs alongside, not inside, the twelve-role delivery flow.

## Implementation ownership

**Yasin** will develop the NextArticle application. This records the planned implementation owner only; no pilot or implementation start is recorded here.

## Responsibilities and boundaries

- **NextRoadmap** owns the living research analysis and prior decisions. **NextArticle** owns the manuscript draft, citations, claim-to-evidence links and manuscript reviews. Pin the analysis revision used for a manuscript without freezing or duplicating the living analysis.
- **NextResult** supplies authorized outcome and limitations evidence. **NextReport** remains the hub for institutional and operational reports; a paper is a separate scholarly output. Use **Next Ethics** and applicable independent research review for permitted data use, disclosure and approvals. NextArticle does not replace ethics review or a venue's peer review.
- Store manuscript revisions and versioned export artifacts through scope-limited **NextCode**; leave sensitive source evidence in its authoritative system and link only approved references. In-app manuscript access carries project and author permissions, not broad access to private records.
- Optional **Article-AI** is built in NextAI and accessed through its API. It can outline, edit and flag gaps, not fabricate references or decide claims, authorship, ethics approval or submission. Humans verify citations, figures, data availability and any required AI disclosure.

## First release

1. Create one manuscript workspace for an authorized project; choose paper type and bind the exact source revision and research question.
2. Draft problem, related work, method, results, limitations and conclusion. Attach approved evidence to each material claim and flag missing support.
3. Track versioned drafts and internal reviewer comments; use clear states: draft, in review, revision requested and ready for human submission.
4. Export a reviewable manuscript for the authors; do not submit or publish automatically. Do not imply causality if the evidence is design, feasibility or observation only.

Pilot one proposed NextVoice → NextVote → NextResult institutional case, or use a synthetic example until an actual study is authorized. Acceptance: a second reviewer can trace material claims to exact approved evidence, spot unresolved issues, and inspect/export only permitted material while the original analysis remains editable. See [research-to-paper workflow](../NextRoadmap/RESEARCH-TO-PAPER.md).

See the [product and pilot analysis](PRODUCT-ANALYSIS.md) for MVP scope, responsibility, permissions, evidence model and acceptance criteria.

## NH-001 versioned LaTeX and PDF build

The canonical editable draft is [Research/NH-001/Article.tex](https://github.com/human-centered-computing/nextarticle/blob/main/Research/NH-001/Article.tex). The repository workflow [Build NH-001 PDF](https://github.com/human-centered-computing/nextarticle/blob/main/.github/workflows/build-nh001-pdf.yml) is restricted to relevant changes on main or manual dispatch and stores an expiring private artifact. Hosted jobs default to disabled: enable only after the private repository's included allowance and stop-spending protection have been verified. Local `latexmk -pdf Article.tex` remains the fallback. See [build instructions](https://github.com/human-centered-computing/nextarticle/blob/main/Research/NH-001/PDF-BUILD.md) and [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions). Compilation does not review or approve manuscript content.

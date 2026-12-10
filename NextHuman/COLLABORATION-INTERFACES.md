# NextHuman, NextHumanAI and NextAI: Boundaries and collaboration flow

[English](COLLABORATION-INTERFACES.md) · [Türkçe](COLLABORATION-INTERFACES.tr.md) · [Deutsch](COLLABORATION-INTERFACES.de.md) · [العربية](COLLABORATION-INTERFACES.ar.md) · [Kurmancî](COLLABORATION-INTERFACES.ku.md) · [Español](COLLABORATION-INTERFACES.es.md) · [简体中文](COLLABORATION-INTERFACES.zh-CN.md) · [日本語](COLLABORATION-INTERFACES.ja.md)

**Main question:** How should people and AI work together while keeping people at the center? [Thirteen criteria in Next Agora](https://github.com/human-centered-computing/nextagora/blob/main/NextDiscussion/human-centered-transformation-architecture/governance/digital-and-ai-governance/human-ai-oversight/NEXT-HUMAN-CRITERIA.md).

| Structure | Responsibility | What it does not own |
| --- | --- | --- |
| [NextHuman](ANALYSIS.md) | Sets criteria for needs, rights, role division, evidence and actual human impact. | Does not run models, grant permissions or decide cases. |
| [NextHumanAI](../NextHumanAI/ANALYSIS.md) | Presents evidence, uncertainty, reasoned objections and options; may support NextCouncil with a brief. | Does not authorize action, independently verify its own work or grant approval. |
| [NextAI](../NextAI/ANALYSIS.md) | Manages models and tools and enforces permission, approval and policy before action, outside the model. | Does not set human outcome criteria, rule on human impact or replace an independent decision. |

## Example: Review a document change with no personal data

1. **Need and criteria:** NextHuman links the affected people’s need to a specific test for whether the change helped.
2. **Proposal and evidence:** NextHumanAI compares the text and sources, keeping the proposal, evidence, risks, dissent and unknowns distinct.
3. **Independent review and decision:** NextAudit verifies evidence where needed. An authorized human in the NextCouncil workflow approves, refuses or requests more information. Record the decision separately from the AI recommendation.
4. **Action and receipt:** Before an action, NextAI checks NextRole authorization and any required NextApproval record. Missing or ambiguous authority blocks the action. Record the result or block in NextLog and verify any claimed change against the target.
5. **Actual impact:** NextResult distinguishes completion from benefit. Evaluate clarity and unintended effects; use NextReport to communicate findings when appropriate.

## Questions to settle before implementation

- Does unauthorized or refused action leave the target unchanged?
- Can an independent reviewer inspect the evidence and transaction record? Does oversight still work when the helper model is unavailable?
- Can a reader distinguish the AI proposal, human decision and observed action outcome?
- Can the benefit be measured in real user outcomes, including unwanted effects?

This is a **design and analysis**, not proof of live integration or permission to implement, publish automatically or deploy.

[Related work](README.md)

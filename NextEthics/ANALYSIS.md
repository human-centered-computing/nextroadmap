# NextEthics — Ethics module analysis

- Plan ID: NETHICS-A01
- Status: Proposed; module direction requested by the founder. Analysis only.
- Canonical English product name: **NextEthics**. Proposed English menu label: **Ethics**.
- Maintenance and independent reviewer: to be designated before implementation.

## 1. Human need and goal

People need an accountable way to challenge potentially harmful uses of data, AI or institutional processes, and to see what safeguards were agreed. NextEthics would keep structured ethical assessments, obligations, dissent and follow-up in one place. Data Ethics is the first scope; future topics can include AI, inclusion and participation. An ethics record is not a blanket approval or a legal determination.

## 2. Current state and related work

[NextData's data-use ethics analysis](../NextData/ANALYSIS.md) already identifies the need for review. [NextAgora's NextEthics discussion proposal](https://github.com/human-centered-computing/nextagora/pull/1) opens **Data Ethics** as the first continuing discussion. Neither is evidence that this module is implemented. No independent runtime or authoritative assignment is established by this analysis.

## 3. Options

Compare a lightweight shared case workflow using existing NextFlow and NextApproval capabilities with a dedicated NextEthics case workspace. Reuse identity, permissions, approval, logs and reporting rather than building duplicates. Choose the implementation only after checking who needs access, how confidentiality is preserved, and whether a separate case lifecycle improves oversight.

## 4. Product boundaries

| Module | Responsibility |
| --- | --- |
| NextAgora | Debate, evidence, alternative viewpoints and unresolved questions; discussion is not a decision. |
| NextEthics | Proposed lifecycle of a scoped ethics case: referral, purpose, affected groups, benefit/harms, alternatives, safeguards, conflicts, independent review, findings, conditions, escalation and reassessment. |
| NextData and other source modules | Enforce approved limits in their own actions; keep protected records in the authoritative source and provide only justified references or data. |
| NextHuman / NextAI, NextAudit and NextCouncil | AI may assist analysis; NextAudit corroborates and inspects evidence; NextCouncil or another competent human body reviews escalated matters and retains decision authority where assigned. |
| NextApproval / NextLog / NextReport | Formal authorization where required; attributable activity logs; separately approved audience-specific reports, respectively. |

## 5. Proposed sequence

1. Define referral criteria, conflicts and recusal, independent review, objections/corrections, escalation and proposed reviewers with affected people and relevant qualified staff.
2. Walk through one synthetic dataset-reuse case from NextData: record potential benefit, assess less intrusive options and harms, and produce allow with safeguards, defer or deny as an advisory finding. Any formal decision remains with the designated authority.
3. Evaluate existing workflow reuse before any integration, permissions, implementation or deployment. Preserve documented dissent, minimization and traceable follow-up.

## 6. Acceptance and human benefit

A review can explain the decision, affected groups, safeguard owner and follow-up date without exposing raw personal records. Unauthorized views are blocked; a reviewer cannot adjudicate their own conflict; unresolved serious concerns do not disappear through averaging or automatic approval. Assess participant comprehension, correction and remediation rather than case-count volume. No worked acceptance result or proven benefit is claimed.

## 7. Review and decision

Open questions include the exact decision and appeal authorities, case categories, service boundaries and first authorized pilot. This record adds NextEthics to the NextLife analysis only. It creates no product repository, automation, permission, live menu, case or operational approval.

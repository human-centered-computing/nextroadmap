# Human-Centered Review Council

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Plan ID:** HCRC-01  
**Status:** Proposed governance / deferred activation — private founding workspace created; no members appointed.  
**Decision date:** 2026-11-26  
**Owner:** Human-Centered Computing (HCC); the accountable human and member appointments will be recorded after approval of the charter.

## 1. Purpose and institutional boundary

Establish an independent governance and oversight body that evaluates whether HCC projects, research, software and AI-assisted work address genuine human needs, respect rights, prevent harm and achieve measurable human benefit. Technical delivery alone is not evidence of benefit. Independence must be established through governance, appointment, conflict-of-interest and access controls, not merely a separate repository.

The proposed body has no governmental or statutory power by virtue of its name, software or documentation. Its internal authority comes from a separately approved HCC charter and delegated project governance. Real-world organizations retain their own lawful authority; where a formal ethics or regulatory review is required, the Council does not replace it.

## 2. Proposed repository structure

The independent private repository `human-centered-review-council` and secret GitHub team were created with human authorization. English is the canonical language. The following are proposed governance documents for review, not an active institution, appointees or decisions.

| Path | Purpose |
|---|---|
| `README.md` | Mission, status, governance and public navigation |
| `CHARTER.md` | Mandate, jurisdiction, authority, limitations, independence and accountability |
| `MEMBERSHIP.md` | Eligibility, nominations, selection, terms, rotation, removal and representation |
| `PROCEDURES.md` | Case intake, scoped individual review, recusals, escalation and appeals |
| `HUMAN-BENEFIT-STANDARD.md` | Evidence and evaluation framework, rights safeguards, uncertainty and review thresholds |
| `templates/REVIEW.md` | Proposal, scope, evidence, review questions, findings, decision and follow-up |
| `reviews/` | Authorized, appropriately protected review summaries and remediation tracking |
| `decisions/` | Versioned reasoned decisions, dissent, corrections and review outcomes |

The initial repository should remain private until privacy, security and publication review; publish safe records and standards only after authorization. Never put confidential case material, personal data or vulnerability details in public repository history. A protected evidence store is a separate future requirement. The founding repository and team exist; no formal member appointment, new access grant or decision authority is active.

## 3. Governance, membership and independence

- Recruit a multidisciplinary body: people affected by the work, technical specialists, domain practitioners, human-rights/ethics/accessibility and evaluation expertise, with appropriate representation for underserved groups. Community participation must be accessible and not merely symbolic.
- No fixed membership size, president, chair, deputy or standing hierarchy. The HCC founder selects real human Council members progressively and exclusively from existing Human-Centered Computing (HCC) members under published eligibility, independence, conflict, consent and privacy rules. Define terms, renewal, removal and appeals. Record and make independently reviewable each selection rationale, confirmed HCC membership, competence, conflicts, consent and delegated authority. Defer contested appointments or scope changes pending independent scrutiny of material conflicts or objections. The founder's selection authority is not a Council leadership role and does not confer authority to direct or overturn independent case decisions. No people have been formally nominated or appointed.
- Each case has an authorized independent human reviewer with the relevant competence and delegated decision scope. Members may take cases asynchronously; case coordination is administrative, not leadership. Authors, project owners evaluating their own work and others with material conflicts disclose and recuse. If competence, independence or authority is missing, defer the case.
- An ordinary review may be approved by one eligible, qualified, non-conflicted human member within documented authority; no full meeting, quorum or collective vote is required. Serious risks, material disputes or missing competence require additional independent review or escalation before approval. Unresolved serious rights or safety concerns cannot be overridden. Charter changes require a documented independent review and accountable HCC human approval, not a compulsory Council-wide vote.
- AI may help retrieve evidence, translate, summarize, identify counterevidence and compare alternatives, but it is not a member, has no vote, cannot issue binding decisions and cannot silently alter its criteria or review itself. Humans decide and record their reasoning.
- Provide a confidential means to raise concerns, accessible correction and appeal; appeals must be considered by qualified, independent, non-conflicted Council members who did not participate in the original contested decision. If none is available, defer the appeal and disputed authorization pending independent review; no founder intervention or original reviewer may override that requirement. Protect participants from retaliation and prohibit automated ranking of people.

## 4. Human-benefit evaluation

Use the existing [NextResult methodology](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextResult), [NextAgora impact research](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAgora/discussions/human-centered-impact-assessment), and [HCC policies](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md). Keep actual outcomes separate from activity and outputs.

| Dimension | Example evidence / proposed questions |
|---|---|
| Need and relevance | Documented need and participation of intended beneficiaries; reasonable alternatives |
| Real benefit | Baseline and follow-up measures relevant to the use case, time/cost burden, quality of life, safety or service access |
| Rights and harms | Privacy, consent where appropriate, security, fairness, discrimination, autonomy, potential or observed adverse effects |
| Inclusion and accessibility | Input from diverse affected groups, barrier analysis, access and usability tests, distribution of benefits and burdens |
| Evidence quality | Provenance, suitable comparison, measurement validity, uncertainty, limitations, alternative explanations and reproducibility |
| Sustainability | Maintainability, energy/resources, dependency risks, long-term service and affordability |

Define context-specific baselines, indicators, expected change, sampling and review dates before implementation where possible. Use qualitative and quantitative evidence; examine negative and missing results. An AI score, commit count, popularity or completed task is not proof of benefit. Do not reduce fundamental rights to a weighted score or offset serious harm with aggregate benefit. Report insufficient evidence honestly; distinguish expected, observed and independently verified effects.

## 5. Review workflow and authority (proposed)

1. **Before development:** Check intended human need, alternatives, baseline, intended benefit, risk and evaluation plan. Prioritize low-bureaucracy research/prototyping; require enhanced review when actually needed for rights, safety, data access or authorized deployment.
2. **During development:** Review changed scope, evidence, accessibility, security and ethical risks at appropriate milestones. Obtain independently reviewed technical results; do not redesign the delivery workflow or take ownership of source code.
3. **Before release:** Assess relevant human-impact safeguards and evidence for the exact revision; produce a reasoned approval, conditional approval (conditions verified before authorized release), request for correction, deferred decision for insufficient evidence, or recommendation/decision to withhold release within expressly delegated internal authority.
4. **After deployment:** Review actual user experience and outcomes against baseline, including unintended harm and differing groups. Recommend corrections and repeat measurement. Material changes trigger a new review.
5. **Accountability:** Record case ID, scope and revision, responsible authorized reviewer and competence, recusals, evidence references and restrictions, findings, uncertainty, reasoned decision, material objections, escalation, conditions, appeal, follow-up owner and due date. Corrections are new documented decisions, not concealed rewrites. Escalate serious safety or rights concerns through authorized channels.

The charter must define which Council decisions are advisory and which are binding internally. Until adoption, all findings are proposals and no authority to stop or approve a release is presumed. An approved internal release gate requires separately implemented and tested enforcement; a repository or PR alone is not enforcement.

## 6. Relationship to existing systems

| Component | Role |
|---|---|
| NextRoadmap | Planning, prerequisites and acceptance criteria; no governing authority |
| NextProject | Authorized project lifecycle, corrective tasks and follow-up |
| NextDeveloper / NextCode | Separate production and evidence; no self-approval |
| NextVoice | Individual experiences, feedback and objections |
| NextVote | Separate authorized human consultation or voting where needed, not a routine Council approval prerequisite |
| [NextResult](../NextResult/README.md) | Human-benefit measurements and evaluation evidence |
| [NextAudit](../NextAudit/README.md) | Independent integrity and technical evidence review |
| [NextContribution](../NextContribution/README.md) | Actual contributions and verified attribution, not human-benefit scores |
| Human-Centered Review Council | Decentralized individual human review and reasoned decisions within approved competence and mandate |
| [NextCouncil](../NextCouncil/README.md) (proposed software) | Tools for case intake, independent reviewer assignment, reasoned decisions, appeals and audit; the software confers no authority. The [private project workspace](https://github.com/human-centered-computing/nextcouncil) exists; implementation is deferred. |

NextAgora remains a discussion and research venue, not the decision-making Council. Keep each integration provider-neutral and respect existing APIs and data boundaries. The Council must also be accountable to independent review and member/community feedback.

## 7. Planned implementation stages and review gates

| Stage | What | Why / acceptance |
|---|---|---|
| HCRC-01A | Draft charter, mandate and relationship to HCC policies | Human review resolves authority, independence and limits; record rationale |
| HCRC-01B | Establish membership, selection and procedural rules | Validate founder selection exclusively from existing HCC members, independently reviewable selection and scope records, representation, delegated individual authority, conflict handling, independent escalation, accessibility and mandatory independent appeal; no fictitious members |
| HCRC-01C | Define benefit standard and review templates | Baseline, evidence, rights/harm and uncertainty criteria traceable to NextResult; stakeholder review |
| HCRC-01D | Create separate organizational repository after authorization | Correct owner/visibility, approved English docs, privacy and licensing review |
| HCRC-01E | Pilot one low-risk synthetic HCC project review | Demonstrate a single authorized reviewer can decide an ordinary case; test missing evidence, out-of-scope review, recusals, material disputes, serious risks, correction, appeal and no AI approval; no real release blocked/authorized by simulation |
| HCRC-01F | Adopt governance and run limited real reviews | Record explicit delegated mandate, actual members/roles, secure access and accountability; evaluate impacts and revise |
| HCRC-01G | Plan NextCouncil digital tooling | Private workspace created; see [NC-01](../NextCouncil/README.md). Implementation, authorization and testing only after human procedure is validated; do not create competing evaluation or voting modules |

## 8. Acceptance criteria and current result

- Charter, membership and decision procedures reviewed and separately approved; founder-led selection from existing HCC members, independent selection-record scrutiny, accountable decision authority, conflict protections and independent appeals verified.
- A sample benefit review shows pre/post indicators and affected-person evidence, uncertainty, harms and correction handling; lack of evidence does not yield approval.
- Independent audit verifies evidence for exact revision; AI cannot vote or bypass human review. A conflicted or out-of-scope member cannot approve; one eligible independent member can decide an ordinary case without meeting or voting. Material disputes and serious unresolved risks require further independent review.
- Safe records, access restrictions and appeal/corrections demonstrated; public summaries contain no unauthorized sensitive data.
- The founding repository and team exist; governance documents remain proposed pending human adoption. No actual appointment, legal power, review decision, runtime tool, enforcement, spending or deployment is claimed. Remaining activation stages are deferred pending human authorization and verification.

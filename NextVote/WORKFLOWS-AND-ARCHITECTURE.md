# NextVote — workflows, architecture and acceptance plan

- Status: **analysis only**; no implementation or deployment is authorized.
- Canonical English name: **NextVote**.
- Read with [existing analysis and decision history](ANALYSIS.md). This document consolidates the direction without removing earlier records.
- Product baseline checked: [NextVote at `1977009`](https://github.com/human-centered-computing/nextvote/commit/197700991d7d4fba35e4a3a6d9998ad777008629) is a documented scaffold, not a verified runtime.
- Human need: people can contribute to institutional decisions using an understandable, accessible and trustworthy process without losing privacy or confusing participation with approval.

## 1. Three user workflows

| Entry | Context | Output and authority |
| --- | --- | --- |
| **Consultation / Get feedback** | Project-linked (select NextProject and scope revision) or standalone institutional decision (institution, unit, subject, owner; no project required). The same project may have multiple consultation rounds. | Group views and a reasoned response from the decision owner. Nonbinding. |
| **Election / Vote** | Standalone authorized candidate or choice election, with a separate formal ballot policy and fixed voting period. | Validated result and applicable finality/appeal states. Binding only under verified governing authority; a survey cannot be promoted to an election by relabeling it. |
| **Meeting decision** | Meeting, attendance and agenda-item revision, e.g. Senate. Multiple agenda items, each with its own rules and result. | Linked decision and minutes. If a separate formal approval is required, initiate it from NextVote through NextApproval. Do not invent a duplicate approval where the validated collective decision itself is authoritative. |

A shared NextDesign interface keeps the entry and status conventions consistent. Shared UI does not mean shared ballot storage or weakened election controls. Do not assume a separate NextMeeting product has already been authorized. NextVoice remains the individual feedback channel; retain exact references so individual accounts, group opinions and official decisions are not conflated.

## 2. User journeys and core states

**Create a consultation:** Choose its context and owner → build questions → set dates, audience, response privacy and optional assurance → preview and check → open a frozen revision → collect answers → close and aggregate → decide continue/revise/seek more input → release an approved version through NextReport if appropriate. Keep distinct draft, scheduled, open, closed, under review and archived states; represent pause/cancellation with a reason. A material change to an open form gets a separate revision/round and review rather than altering the questions already answered.

**Formal vote or meeting decision:** Document competent authority and opening rules → freeze eligible roster/policy, agenda or candidates and dates → open → receive eligible submissions → close → tally and validate → keep provisional while any required review/challenge is unresolved → finalize, invalidate or rerun under approved rules → link the authorized outcome to minutes/decision and reporting. A missing quorum or unresolved tie is an explicit state, not a fabricated winner. Do not apply a universal quorum, majority or recount formula.

## 3. Audience, timing and confirmation

- Configure approved NextID or NextWork group sources, prior project contributors, authorized verified attributes, or bounded AND/OR combinations; document which of these sources is implemented before use. Separate invitation, eligibility, accepted response and report visibility. A forwarded link is not access. e-Devlet authentication does not itself verify that needed attributes may be accessed.
- Enforce institution, opening/closing instants in a recorded named time zone, audience-rule revision and the declared duplicate policy on the server. Use the defined live or frozen-cohort policy. When evidence is unavailable, distinguish unresolved from not eligible and provide the approved retry/review route. In named eligible rounds, count accepted participation once per governed participant slot; do not claim perfect deduplication in anonymous/open surveys without a tested, privacy-preserving mechanism.
- Basic advisory survey defaults to no NextApproval requirement. Optional or mandatory assurance is an explicit policy. NextApproval keeps “I attended,” “I participated” and “I approve this exact decision” separate; neither login nor attendance satisfies a decision approval. Acknowledgment submitted before the actual response is not completed participation. Use stronger confirmation, including e-signature, only under applicable approved policy.
- Any named participant list shows only the permitted participation status to specifically authorized roles; not answers or a secret preference. An anonymous view must not become identifiable through completion receipts, timestamps, logs or exports. If a proposed receipt design cannot preserve ballot secrecy, defer that feature rather than linking identity to a vote.

## 4. Native Java design and minimum domain records

**Decision:** build the advisory survey service in-house with Java and use native NextDesign/NextLife UI. SurveyJS/LimeSurvey are prior alternatives, not initial dependencies. Follow the existing Java product conventions only after confirming exact version, database, migrations, integration standards and deployment baseline. Keep an approved bounded question schema; no arbitrary executable form logic.

- **Survey definition / revision:** institution, context reference, owner, title, mode, lifecycle times, question/option IDs, text/language, types, validation, audience/rule version, privacy and duplicate policy, required authorization and protection settings.
- **Participation:** event/revision, minimal proof of eligibility and submission completion where appropriate, timestamps and idempotency state. Separate from answers except where a named use explicitly requires and authorizes a link. Never retain a raw identity profile solely to check eligibility.
- **Response:** event and immutable form revision, bounded answer values, schema/version validation, correction/withdrawal relationship if approved. Separate protected answers, metadata and export privileges.
- **Meeting / agenda / vote:** authorized roster and attendance references, agenda and vote rule revisions, result/tally references, adoption/approval state, challenges and minutes. **Secret ballots do not live in the survey response store.** Preserve separation between eligibility, secret ballot, tally, and public result; formal-election engine/interface remains an independent design decision.
- **Result and audit:** per-question denominators, counts or derived measures with units, null/missing/suppressed states, aggregation version, decision response and protected evidence references. Trace version changes without retaining unnecessary personal data. Domain owner checks are authoritative; UI controls are not a security barrier.

## 5. Modules and roles

| Integration | Owned boundary |
| --- | --- |
| NextID / NextRole | Person, group or service identity and scoped permissions. Distinguish organizer/owner, respondent or voter, chair/secretariat, decision authority, data reviewer and independent auditor. No authority by title alone. |
| NextProject / NextVoice | Project context and individual participation sources remain authoritative. Link scopes, don't replicate case data or assume prior feedback confers voter status. |
| NextApproval / NextFlow / NextNotify | Assurance and approvals, orchestration, and notices respectively. Notify with secure reference only, recheck access on opening. No notice or receipt substitutes for a vote or approval. |
| NextData / NextResult / NextReport | Authorized access to descriptive evidence, independent human-benefit assessment, and report creation/release respectively. Distinguish survey opinion from verified outcome. Apply audience, time and protection modes before release. |
| NextLog / NextAudit / Next Ethics | Safe attributable activity, independent evidence review and sensitive-use ethical review. Log no ballot contents, raw answer payloads or credential material. Do not use auditing as reason to disclose secret choices. |

## 6. Delivery sequence and acceptance gates

1. **Java advisory consultation pilot:** native authoring for single choice, multiple choice, rating and open text; supported language/RTL, keyboard and mobile checks. Test a synthetic Şanlıurfa employment consultation and a standalone service-hours consultation. Verify narrow access, frozen revisions, cutoff boundaries, forwarded links, repeat requests, concurrent submission and report handoff.
2. **Participation and reporting assurance:** test optional vs required NextApproval steps, precise confirmation meaning, approved anonymous or confidential report snapshots, correct denominators, small-group suppression, expiry and protected export paths. Test unauthorized reader, revoked role, failed notification and unavailable eligibility source. Results cannot leak through alternate views or copies.
3. **Meeting pilot:** synthetic agenda and attendance; distinct approval requirement, insufficient quorum, dissent, corrected agenda version, challenge and finalized result. Verify history and responsible follow-up without duplicate approvals or automatic unrelated implementation.
4. **Formal election gate:** compare separately reviewed engines or other approved proceedings against exact institutional rules. Review ballot secrecy, verifiability, coercion, compromised device, accessibility, independent tally/recount, evidence retention and outage recovery. Do not implement custom cryptography as a routine extension of Java surveys or run a real election without independent authorization and acceptance.
5. **Evaluate benefit:** compare completion effort, accessibility barriers, duplicate/invalid processing, time to useful decision, challenge handling and whether participants understand what happened next. Participation count alone is not benefit. NextResult evaluates actual outcomes after intervention.

## 7. Open decisions before implementation

Name accountable owners and independent reviewers; confirm permitted NextWork/external eligibility sources; define minimum form editor and evidence retention; settle formal attendance and quorum rules, challenge/recount windows and finality; review e-signature and optional NextLedger evidence as separate assurance choices. Agree explicit thresholds and synthetic acceptance data before code or live collection. No code, data, election, publication or authority changed by this analysis.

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

## 8. Question-type catalog and NextStorage attachments

**Founder direction:** keep NextVote an independent survey product, with an extensible, versioned catalog rather than a permanent four-type limit. Store all uploaded files in NextStorage. Surveys without attachments should remain usable without invoking the storage integration.

| Family | Proposed question types and validation |
| --- | --- |
| Choice | Yes/no, single choice, multiple choice, dropdown/searchable choice, “other” with text; stable option IDs, limits and optional nonresponse. |
| Text | Short and long response; bounded length and explicit optional format checks. Separate display-only text from an answer. |
| Scale and priority | Numeric/star rating, Likert, sliders, rank order and point allocation; document labeled anchors, direction, ties where permitted and total constraints. |
| Matrix and repeated structure | Grid with single or multi choice, Likert matrix and bounded repeated groups; validate rows separately and offer accessible non-grid rendering. |
| Typed data | Number/currency or unit-based values, date/time/range and optional typed fields, using explicit local format, semantics and time zone. Only collect contact or identity fields where justified. |
| Files and supporting material | Upload a picture, PDF, document or other institution-approved file type as an answer; allow separately scoped organizer reference attachments. Define optional/required, allowed types, count and size per question/version. |
| Survey composition | Pages, grouping, instructions, accessible validation, conditional visibility and branching using a bounded declarative rule set. Define whether answers hidden by branching are discarded or excluded; no arbitrary scripts. |

The previous four question types are a first delivery slice, not a catalog limit. Extend each type through versioned validation and accessible rendering; distinguish missing, not applicable, intentional blank and invalid. Keep **file uploads outside the secret-ballot payload**. For a secret formal election, no survey-style attachment field; any authorized supporting documents are separate references that cannot identify a ballot or disclose a choice.

**Integration flow:** NextVote creates a scoped upload intent for the exact institution, form revision, question or organizer asset and participant context. NextStorage receives the bytes, validates declared and actual format/size, checks and quarantines as needed, and returns a protected object/version reference when allowed. NextVote stores only the reference and permitted status, rechecks the reference at final submission and never treats a queued, rejected or unbound file as accepted. Define explicit behavior for pending checks and closing windows; do not silently accept late responses. Resolve authorized previews/downloads with fresh access checks and short-lived scoped links, not public bucket links. Response removal/correction and abandoned upload cleanup follow approved retention/hold rules. Store only aggregate attachment status in ordinary reporting unless specific content access is separately approved.

**Acceptance to design:** validate each enabled question type server-side, Turkish and other supported languages, RTL/keyboard and equivalent accessible controls; deny unsupported type, mismatched file type, cross-tenant/reference reuse and unauthorized download; verify quarantine, limits, timeline/close behavior, retries and storage outage. No files or code were uploaded by this analysis.

## 9. NextVote Rules — per-event settings

**Founder decision:** provide a **NextVote Rules** area in each survey's settings. Do not impose one response, attachment or visibility policy on all surveys. An authorized organizer builds a versioned rule set for the event; institution-wide mandatory policy, privacy controls and applicable formal election requirements remain enforced and cannot be disabled in this screen. Offer only settings relevant to the selected workflow; advisory survey options do not authorize formal voting rules.

| Settings group | Configurable subject |
| --- | --- |
| Audience, dates and access | Eligible people/groups and approved predicates; open/close times and time zone; invitations and link behavior; verified/unresolved handling. |
| Response lifecycle | Whether drafts are allowed; whether and until when an accepted response may be updated; repeat-participation policy where compatible with anonymity; submission confirmation or required NextApproval step. |
| Questions and files | Required fields, limits and branching; permitted formats, size and count; late/pending upload behavior, compatible with NextStorage's mandatory restrictions. |
| Privacy and results | Named, confidential or anonymous mode as approved; separate access to participation lists, raw responses and aggregates; NextReport handoff and publication constraints. Never present a setting as anonymized if reidentification remains possible. |
| Formal mode only | Roster, quorum, approved tally/selection and challenge/finality rules, and any mandatory assurance. Require the separately authorized institutional profile and appropriate review. |

Show an understandable rule preview, inherited required controls, conflicts and explicit defaults before opening. Freeze the applied rule version with the event and use it in server-side validation. An authorized change affecting participant rights, eligibility, questionnaire or tally must follow an approved amendment/new-round path; no silent retroactive changes. Keep reason, approver, time and version history. Proposed acceptance includes two surveys with different permitted policies, attempts to disable a mandatory rule, a close-time upload in each allowed regime, reproducible results under the correct version, and access changes that do not expose existing answers. Analysis only: no rules, schedules or live survey configured.

### Next Ethics in NextVote Rules

Expose a **Next Ethics** section within each event's NextVote Rules. Show why review is or is not required under approved policy, open a linked review against the exact question, audience, attachment and disclosure-rule version, and surface permitted statuses and correction requests. Examples warranting review under the applicable profile include protected personal attributes or attachments, identifiable access, new use of existing data, or a proposed publication with elevated disclosure risk. The event organizer may initiate review but cannot exempt an event from a mandatory gate.

Next Ethics remains the review workspace and source of the decision or required safeguards. Every Next Ethics approval is by the directly authorized assignee, never a delegate. NextVote enforces the effective review for the applicable step (opening, collection, or release); a pending/rejected review or changed reviewed scope must not be treated as valid approval. For a public report, NextReport still enforces its separate publication policy. Display only authorized status and safe reasons in NextVote, not private ethics case material. This is a proposed interface and control, not a live menu change or approval.

### Objection, cancellation and independent evidence review

Provide a scoped objection route in NextVote and a separate reasoned cancellation action for the competent authority. Examples include denied eligibility, a wrong opening rule, suspected tally discrepancies, or material privacy concerns. Preserve the exact event/rule version, provisional result and protected evidence; opening an objection alone does not cancel an event or satisfy a decision gate. Follow the approved policy for pausing finality or publication while a material challenge is open.

Route relevant cases to **NextAudit** for independent examination of the rule version, authorized process, aggregate/tally evidence, timestamped records and safe NextLog references. Record finding, shortcomings or insufficient evidence with the examined scope. No raw secret ballot, identity-to-choice map or unnecessary private record may be disclosed. A recount requires separately authorized evidence and procedures. The competent decision-maker records the disposition and reason (uphold, correct, recount, cancel or rerun as applicable), with required NextApproval decision evidence. Preserve prior versions and safe notification/rectification; do not quietly delete history. Define objection windows, reviewers and decision authority before a real event. Analysis only.

#### Step-by-step objection and disposition workflow

| Step | Accountable module and action | Recorded output |
| --- | --- | --- |
| 1. Lodge | In NextVote, the authorized person selects the event and affected issue, states the reason and optionally supplies protected evidence through NextStorage. Do not ask them to reveal a secret choice. | Unique case ID, receipt, submitted time and precise event/result version. |
| 2. Screen | Authorized intake checks standing, filing window, completeness, duplicate cases, scope and conflicts. Preserve receipt even if the case is routed elsewhere or deemed inadmissible; give a reason and any permitted review route. | Admitted, correction requested, referred, or inadmissible with reason. |
| 3. Preserve and assess hold | Preserve the frozen rules, provisional tally, permitted evidence references and log trace. The competent authority applies the predeclared hold policy: leave the result provisional, pause publication/finality if required, or allow unaffected processing. No automatic cancellation. | Recorded hold decision, affected scope, reviewer assignment and reasons. |
| 4. Independently verify | NextAudit compares the relevant rules, eligibility/timing records, tally evidence and safe NextLog traces. Reassign on conflict. Protect secret ballots and separate facts from missing material; don't infer wrongdoing from a gap. | Scoped supporting, conflicting or insufficient evidence finding and recommended follow-up, not a binding decision. |
| 5. Decide | The directly competent decision-maker reviews the case and finding. Uphold, correct a permitted error, authorize a recount, cancel, authorize a rerun, or request more evidence as rules allow. Use NextApproval when formal authorization is required. | Version-bound disposition, rationale, actor, scope and any further challenge channel/time window. |
| 6. Execute disposition | NextVote applies only the authorized action. Recount under the preserved approved rules and required oversight; rerun as a separately authorized new event; cancellation stops validity without deleting history. | New traceable result version, permitted recount evidence or canceled/superseded state. |
| 7. Communicate and resume | NextNotify informs eligible recipients with a protected link and minimal safe details. NextReport publishes or corrects approved versions only after applicable holds and release checks. | Outcome notice, authorized report version and linked correction/withdrawal if needed. |
| 8. Close or escalate | Confirm the recorded decision was applied, review any remaining remedy and close the case; keep authorized history. If a further challenge is allowed, record it separately and link it to the decision. | Closure, reasons, audit trail and follow-up owner. |

Before a real event, approve case eligibility, deadlines and institution time zone, scope of holds, independence rules, recount trigger, finality and escalation. Preserve a safe status for the requester even when evidence remains restricted. Proposed tests: late/inadmissible objection with reason; duplicate intake; conflicted reviewer; missing evidence; provisional hold and release; correction/recount without exposing a ballot; canceled event replaced by a distinct rerun. Analysis only.

### Default rule profiles originate in Next Ethics

Before an organizer creates a publishable survey or formal vote, NextVote loads the institution-approved, versioned default rule profile from Next Ethics for the selected workflow. This is the general workflow, not limited to a pilot example. The profile supplies baseline settings for privacy, eligibility, participation/response, attachments, results and publication, and objection/disposition rules; each flow only shows applicable fields. Mandatory institutional/formal constraints are referenced in the profile and retain their designated authority.

In **NextVote Rules**, show each inherited value, its source/version and whether it is locked or editable. An authorized organizer can adjust editable values within allowed bounds, for example the objection window, designated route and allowed response changes. Broader exceptions require a new scoped review where policy permits; locked safeguards cannot be removed locally. Validate the merged rule set and required review before publishing; preserve a frozen version of the effective rules for that event. Later profile updates do not silently alter an open event. If no approved profile or mandatory rule can be verified, hold publication and show the gap. Analysis only.

## 10. Business roles and separation of responsibilities

| Role | Scope and boundary |
| --- | --- |
| **Event Organizer** | Creates and configures a scoped consultation, election or meeting vote; requests required review and proposes dates/audience. Does not gain authority to approve their own high-risk event or alter a live ballot. |
| **Questionnaire Editor** | Edits draft questions and approved instructions only. No event launch, eligibility changes, raw-response access or after-open edits by default. |
| **Survey Participant** | Submits an advisory response only if the event's enrollment and eligibility rules permit. Sees own confirmation and authorized report, not other responses. |
| **Eligible Voter** | Casts a formal ballot in the exact event and window if the approved roster/rules permit. A voter, candidate or chair title is not approval, scrutiny or certificate authority. |
| **Meeting Chair** | Opens/closes the authorized meeting or agenda vote under its rules. No ability to reveal secret choices or certify own work where independent review is required. |
| **Meeting Secretary** | Maintains permitted roster/attendance references, agenda and minutes; links the validated result to the agenda item. Does not silently change the rules, votes or approved decision. |
| **Election/Tally Officer** | Administers the approved tally procedure or receives the permitted result from the independent ballot service. Specialized cryptographic trustee duties, if selected, require separate scoped assignments and review. No private identity-to-vote view. |
| **Result Authority** | Independently validates/finalizes the result or records the competent authority's formal disposition, within assigned scope. Required approvals stay in NextApproval. |
| **Objection Reviewer** | Reviews an assigned challenge and gathers authorized evidence without reviewing a conflicted decision. Refer evidence verification to independent NextAudit where required. Cannot reveal a secret ballot or automatically cancel an event. |
| **Report Analyst** | Uses approved aggregates for analysis and NextReport handoff; separately scoped access required for protected source responses. This role does not publish or grant report access. |
| **Independent Auditor** | Reads purpose-limited evidence under NextAudit authority; no rule editing, ballot changes or effective approval. Reuse the existing auditor role rather than create a competing authority. |

Coarse role assignments are not eligibility. Scope event-level actions by institution, workflow, exact event and effective date; derive ballot eligibility from the approved roster/rule and validate in the product. Reuse directly assigned Next Ethics reviewers, NextApproval approvers and NextReport publishers for their own separate authorities. Prevent prohibited combinations and conflicts; no raw vote access is implied by administration, audit or result approval. These are proposed roles, not live assignments.

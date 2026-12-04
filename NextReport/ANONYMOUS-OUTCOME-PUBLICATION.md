# NREP-A02 — anonymous human-benefit reporting, research access and publication

- Date: 2026-12-03; status **Proposed — analysis only**.
- Decision source: founder clarified that NextResult measures actual human benefit and NextReport publishes anonymized visualizations, charts, data and reports accessible according to authorization, supporting academics and the human-centered council.
- Product owner: independent [NextReport](https://github.com/human-centered-computing/nextreport); accountable human, privacy/data controller, academic/domain reviewers and independent reviewer to be recorded. AI-assisted.
- Related: [NREP-A01](ANALYSIS.md), [NextResult](../NextResult/ANALYSIS.md), [NextView](../NextView/ANALYSIS.md), [NextCouncil](../NextCouncil/ANALYSIS.md), [Human-Centered Review Council](../Human-Centered-Review-Council/ANALYSIS.md), [existing NextResult publication policy](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextResult/PUBLICATION_POLICY.md) (reviewed blob `c4e61e3eaf63a9530bf16a0ae6cd2f4cc184d4b0`). The existing privacy and human approval gates remain authoritative; no collection, processing, disclosure, release, budget or development authorization follows from this analysis.

## 1. Human need and goal

Affected people, researchers and independent human-centered reviewers need trustworthy, interpretable evidence of whether an institutional action actually improved people's lives. NextResult owns the measurement, evidence synthesis, uncertainty, harms and verification state. NextReport turns authorized outcome evidence into reproducible, disclosure-reviewed anonymous reports, readable charts and permitted structured datasets; it supports transparent scientific study and informed governance without exposing individuals or turning operational metrics into human-benefit findings.

Scope includes individually submitted feedback/response outcomes, institutional service/task/project results, approved collective measures, and existing software/support assessments. The latter remain distinct constructs (NSUP-A01/NV-A03); no forced aggregation into one score. Non-goals: raw case register, personal profiling, ranking students/employees, research surveillance, unreviewed public export, replacing NextResult's evaluation algorithm or NextCouncil's oversight records.

## 2. Observed baseline, gaps and reuse

- [NextReport main d4adf06c](https://github.com/human-centered-computing/nextreport/commit/d4adf06c7f00f21b692f2e554b849f783efec3a4) and [README](https://github.com/human-centered-computing/nextreport/blob/d4adf06c7f00f21b692f2e554b849f783efec3a4/README.md): documentation scaffold; no migrated application implementation reported. The [Framework spec](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextReport/README.md) (blob `7d79045fb5201c40dabb23ba8e946c479b700984`) defines reports, analytics and exports, not a running pipeline.
- [NextResult main 971ba1ba](https://github.com/human-centered-computing/nextresult/commit/971ba1ba1393bf434d97e9da9191f6333cd63625) records merged versioned NextVoice usefulness evidence and withdrawals. [NextVoice completion](../NextVoice/COMPLETION.md) documents local pilot checks. The NextResult README's architecture-only description is older than the scoped merged pilot; neither source establishes an implemented anonymous publication pipeline or independently verified real human benefit. Current deployment and data availability have not been checked here.
- [NextView main 068bf27b](https://github.com/human-centered-computing/nextview/commit/068bf27bf22f83515ba6dab0b394a086e63854e9) is a documentation scaffold commit. Prior [NextView analysis](../NextView/ANALYSIS.md) identifies a personal Superset Core candidate. Native charts/tables and reusable report rendering or the existing NextView/Superset candidate may be evaluated; no new analytics platform selected. Review exact versions/source/license/transitive dependencies, accessibility, export quality, query isolation, maintenance, storage/compute/cost and rollback. A simple approved static-report or no-build synthetic pilot may validate need before richer tooling.

## 3. Separation of responsibilities

| Module / actor | Authoritative role |
|---|---|
| NextVoice | Individual feedback, response/solution usefulness and contextual project outcome inputs. |
| NextSupport | Software experience and technical assistance assessments as distinct constructs. |
| NextVote | Authorized collective measures; preserve ballot secrecy. |
| NextTask / NextProject | Actual intervention and delivery evidence, not independently verified benefit. |
| NextResult | Define and perform human-benefit assessment with evidence, baseline/follow-up, indicator definitions, uncertainty, harms, rights, evaluation version and status; maintain protected records and produce purpose-limited candidate aggregates or approved safe release packages. |
| NextReport | Own report definitions, safe datasets/snapshots, disclosure review workflow, audience/access policy enforcement, report versioning, visualization/export and publication lifecycle. Never change scientific findings or independently certify the outcome. |
| NextView | Reusable accessible visualization and presentation components over approved datasets; not an independent data-release bypass or raw-query service. |
| NextData / NextStorage | Governed data/storage services where appropriate; no raw protected evidence in report storage, no public access to private source zones. |
| NextID / NextRole / NextOrg / NextConfig | Identity, authorized roles/institution scope, institution-specific data policy and configuration. |
| HCTA / NextHuman | Human-centered and methodological scrutiny; AI assistance is not final authorization. |
| NextAudit / NextApproval | Independently verify provenance/access/disclosure; authorized human records release decision and exact version. |
| Human-Centered Review Council / NextCouncil | Use authorized anonymous NextReport evidence in reasoned review; NextCouncil remains authoritative for oversight cases and council/NextHuman reports and decisions. NextReport may distribute a separately approved anonymous summary; does not replace Council records or grant raw access. |
| Academic users | Research approved datasets/reports with methods and data dictionary; propose follow-up within applicable authorization. Access level and ethical/legal review are not inferred from title alone. |

### Data flow and separation

```
NextVoice / NextSupport / NextVote / NextTask / NextProject / authorized facts
  -> NextResult protected outcome evaluation (not public)
  -> candidate safe aggregate + evaluation version + evidence metadata
  -> NextReport disclosure-risk/quality checks, authorized human approval
  -> immutable approved audience-specific dataset + report version
  -> NextReport catalog / accessible chart & data views / approved exports
     (NextView components may render only the approved data)
  -> academic study / Council review / authorized institutional learning
  -> proposals and corrections to NextRoadmap or appropriate source owner
```

## 4. Proposed NextReport functional requirements

- **NREP-R01 — report catalog and discovery.** Search and filter by approved institution, service/project category, time interval, outcome dimension, assessment status and release version. Only safe approved dimensions can be offered; catalog metadata, counts and search previews also enforce audience scopes. No protected project/case identifier in public documents.
- **NREP-R02 — visualization and export.** Show time-series, distributions, before/after comparisons, accessible tables, uncertainty, denominators and clearly labeled insufficient/mixed/negative results and harms. Use alternative text, table equivalents, keyboard navigation, non-color-only meaning and EN canonical/default/fallback with TR/DE/AR including RTL. Approved export formats proposed: aggregate CSV/JSON with data dictionary and metadata, accessible PDF/report, charts; all formats use same approved snapshot and risk checks. No arbitrary unreviewed SQL, raw drilling, hidden tooltip data or metadata leakage.
- **NREP-R03 — reproducible academic package.** Dataset ID/version, safe release ID, period, scope, units, indicator and method/algorithm version, survey/instrument version, sampling design, baseline/comparison, counts/denominators, missing/excluded values, distribution/uncertainty, suppression markers, known confounding/limitations, provenance and approval status. Provide stable citation and revision/correction notice; license/use conditions after appropriate review. Pseudonymized or row-level research requests are outside the anonymous report catalog and need separately authorized controlled research protocol and secure environment; never label such data anonymous by default.
- **NREP-R04 — Council and institutional workspace.** Council members and authorized analysts may view approved outcomes and trends appropriate to their remit, compare needs vs expected/observed/verified benefit, review harm and evidence quality, cite released snapshot in NextCouncil decisions and initiate reviewed improvements/requests through established workflows. NextReport does not manufacture a Council decision, approve a project or automatically grant confidential evidence access.
- **NREP-R05 — release management.** Versioned report template, candidate→disclosure review→substantive review→authorized approval→published for explicitly approved audience→corrected/withdrawn. Every release pins approved snapshot, source evaluation version, definition/transformation policy, audience, reviewer decision, date, uncertainty and audit references. Freeze versions; changes or expanded access require new review. Invalid/stale approvals block publication. Withdraw online artifacts and caches where feasible, mark citations and explain redistributions cannot be recalled. Propagate corrections/withdrawals from NextResult without silently overwriting history. Do not publish protected evidence IDs or raw notes.

## 5. Access and anonymization policy

| Access level | Dataset / report access |
|---|---|
| Public | Only expressly public-approved, independently risk-reviewed safe aggregates and their matching exports; public release is optional, not default. |
| Academic research | Authenticated approved researcher with specific institutional/purpose scope; approved anonymous reports and aggregate dataset packages within that scope. No blanket raw-data access. |
| Council / authorized institutional reviewer | Authenticated role, remit and explicit institution/report scope; approved anonymous reporting workspace. Protected case-level evidence, if genuinely necessary and separately authorized, stays in NextResult/source or NextCouncil protected case workspace, not anonymous report views. |
| Publisher / privacy reviewer | Scoped candidate preparation/review and release permissions; separate author/reviewer/authorized approver; no self-approval; protected access only when required under source policy. |

Authorization is enforced server-side for every list, view, filter, export and signed download; role alone is insufficient (tenant/purpose/release audience/current permission). Revocation denies positive and negative probes equally; audit downloads/release events with minimal metadata. Cache keys include policy/audience and scope; do not share restricted artifacts through public URLs. NextReport's ordinary serving layer has no access to raw NextVoice cases, individual vote choices, NextSupport attachments or NextResult protected evidence.

Anonymization must be evaluated, not assumed: removal of names, hashes and pseudonyms alone insufficient. Broaden categories/time/geography, suppress rare/small cells and complementary totals as necessary, constrain approved filter combinations, guard repeated differencing and cross-release linkage/inference, avoid text quotes and precise identifiers/timestamps, apply query limits or formal privacy techniques where warranted and reviewed. There is no universal group-size guarantee; choose contextual thresholds/release policy with privacy specialists. Do not expose unsafe data via CSV, PDF, labels, filenames, tooltip, chart hidden columns, API, browser cache or logs. Restrict access even for anonymous reports when purpose/approval requires. Fail closed when residual disclosure risk is unacceptable: broader aggregate or no publication. Preserve minority/negative findings by safe higher-level summaries where possible, do not disguise exclusion. Actual lawful basis, data rights, institutional research protocol, privacy/security and ethics review are prerequisites; this is not a legal compliance determination.

## 6. Human benefit and report quality

Report creation does not itself prove human benefit. NextResult provides expected/observed/independently verified status, evidence quality and uncertainty, not an opaque ranking. Show separately:
- NextVoice feedback response/solution (existing voluntary 1–10 usefulness), information and institutional process outcomes;
- NextSupport software and assistance experience;
- NextVote authorized group measures, without identifying ballots;
- project/task actual outcomes, before/after time/effort, accessibility, recurrence, life-quality or other approved domain indicators and adverse impacts;
- missing results and limitations.

Report quality and benefit may be measured with a consent-reviewed pilot: time for an academic/council reviewer to locate and correctly interpret an approved result, reproducibility of report totals, comprehension of uncertainty and suppression, accessible use, and evidence-based corrective decisions. Define baseline, representative tasks, thresholds and independent reviewer before pilot; count downloads only as usage, not human benefit. No unsafe disclosure permitted regardless of usefulness.

## 7. Development sequence (proposed, not authorized)

| Phase | Deliverable and prerequisites |
|---|---|
| REP-00 | Inventory exact NextResult, NextReport/NextView/legacy source and current deployment versions. Define candidate sources, audience, controller/purpose, ethics/privacy risks, data dictionary and outcome baseline. HCTA, independent reviewers and human owner review. |
| REP-01 | Architecture/reuse decision: versioned NextResult results→candidate aggregate contract (separate protected IDs and safe publication IDs), safe snapshots, per-audience authorization, immutable provenance/reviewer controls. Synthetic schema and access tests. No direct raw BI connection. |
| REP-02 | MVP NextReport catalog, safe approved snapshots, accessible table/chart, one export package and reviewer/approval workflow; reuse NextView components only against safe data. First fixture entirely synthetic. |
| REP-03 | Academic scoped access/data dictionary, Council report links, approved broader formats, audit, corrections/withdrawal, caching and revocation tests; review usability/accessibility/uncertainty. |
| REP-04 | Permission-reviewed pilot on one approved real result only after source owner and privacy/ethics/human sign-off. Independent re-identification testing, quality/benefit evaluation; expand only with adequate evidence. Any public release separately authorized. |

Follow existing NextDeveloper review/role sequence, product repo boundaries, NextConfig institutional settings, four-language UI, source/test revision record, backup/rollback and human release gate. No calendar deadline, new dependency, public visibility or budget approved.

## 8. Proposed acceptance checks

| ID | Acceptance |
|---|---|
| REP-T01 | Snapshot faithfully matches the approved NextResult evaluation version, units, counts, denominator, uncertainty, negative/insufficient state; independent reproduction on synthetic source. |
| REP-T02 | Public, researcher, Council and publisher scopes enforced at catalog, chart, API, export and cache; wrong tenant/purpose/role denied; revocation invalidates access. |
| REP-T03 | Small/rare-group and complementary/differencing/linkage probes cannot expose protected values; raw case IDs, free text, identities and ballots absent from all formats and metadata. Unsafe release is blocked/suppressed. |
| REP-T04 | Chart/table/CSV/JSON/PDF outputs reflect same approved version, with accessible equivalence and localization; no hidden unapproved data or precision. |
| REP-T05 | Missing baseline, no response, changed instrument and mixed/negative outcomes remain labeled; ratings/closure not converted to verified benefit. |
| REP-T06 | Independent reviewers can reproduce a reported indicator using approved aggregate, definition and method; no access to source identity required. |
| REP-T07 | Separate author/reviewer/approver; stale or unapproved version cannot publish; correction/withdrawal propagates to catalog, exports and caches with clear history. |
| REP-T08 | NextCouncil references approved report version while retaining authoritative decision; academic use respects approved scope; user testing with synthetic data before any lawful real release. |

Current status: analysis and proposed roadmap; no live UI, publication workflow, privacy guarantee, legal opinion, implementation or measured benefit verified. Responsible owner and independent reviewer pending. Existing NextResult publication principles are preserved and technically separated from report delivery.


## 2026-12-03 — transparency and institutional accountability (NREP-R06)

The founder explicitly identified transparency as a core purpose of NextReport. Transparency means people can understand what the institution did, why, what actually changed for affected people and where evidence is insufficient. NextReport makes independently evaluated NextResult findings accessible to approved audiences; it is not a promotional dashboard.

- Include expected vs observed/independently verified outcome, baseline and comparison, method, evidence coverage, limitations/uncertainty, positive, mixed and negative outcomes, unresolved harms, planned corrective action and follow-up status. Do not cherry-pick only successful projects or silently remove adverse results. Publish safe aggregate status and reasons when data is incomplete or cannot be released, where even such metadata is non-identifying and authorized.
- Maintain versioned publication history, safe coverage indicators, release/withholding/correction decisions and reason categories; allow correction/challenge via appropriate source workflow. Propose a reviewed publication schedule/completeness policy to prevent selective disclosure; no automatic publication.
- Academic readers and the human-centered Council may independently inspect authorized anonymized evidence, question methodology and recommend corrections. NextCouncil/human reviewers and competent privacy/legal authorities retain decision authority; disclose aggregate decision reasons where safe. Transparency does not mean unlimited access to raw records, identities or private deliberations.
- Apply the existing privacy-preserving publication policy, audience-specific approval and re-identification review to all releases. If safe publication is not possible, suppress/generalize or withhold rather than compromise human rights. Do not use transparency as a reason to expose identifiable people.

Proposed acceptance: synthetic mixed/negative/insufficient outcomes visible with appropriate interpretation; withheld data clearly distinguished from zero/no problem; publication version and safe correction history traceable; unauthorized audience and re-identification probes fail closed; independent reader can identify what changed, what is uncertain and which corrective actions remain. Measure accessible comprehension and accountability/follow-up, not number of published reports. No actual release, disclosure authorization or empirical outcome claimed.

## 2026-12-04 — NextReport / Vote: consultation results and public reporting

**Scope:** Apply the existing NextReport review and disclosure model to both project-linked and independent institutional [NextVote consultations](../NextVote/ANALYSIS.md). A Vote report records what respondents said and how the decision owner responded. It is not a binding result, an official decision created by NextReport, or proof of actual human benefit. Independently evaluated outcome evidence remains a distinct NextResult report type, even when both reports concern the same project.

| Record | Owner and minimum content |
| --- | --- |
| Source consultation result | NextVote: exact round and question version, approved audience definition and rule version, collection dates, permitted aggregate counts, denominator provenance, nonresponse and source revision. NextVote owns individual answers; NextReport does not import them by default. |
| Internal Vote report | NextReport: context (project and scope revision, or institutional decision and responsible unit), question-level distributions and limitations, minority views where safely summarized, and a link to the responsible person's documented response (proceed, revise, consult again, or no change, with reasons). Restrict the internal report to authorized audiences. |
| Public Vote report, if required and approved | NextReport → Vote: publish a separately generated, versioned snapshot containing only approved safe aggregates and understandable decision follow-up. No names, raw answer text, hidden internal references, individual ballot data, or identifying subgroup combinations. Public export must use the same protected snapshot as the public page. |

**Proposed workflow:** closed NextVote round → validated aggregate and source/version reference → internal report draft → methodological and privacy review → publish a safe snapshot only if required and approved, otherwise retain internally → correct or withdraw with a traceable reviewed version. Keep public search, download and API confined to the approved snapshot. A published report cannot change the original survey, project or institutional decision.

**Calculation safeguards:** Show participation rate only when the denominator is known and meaningful (e.g. a fixed invited cohort); a criteria-based open link may have only a response count, not a defensible participation rate. Show each question's actual denominator and explain multi-select percentages and missing answers. Suppress or combine small groups and check cross-round inference before public release; mark suppressed/unknown rather than displaying zero. Preserve material dissent without copying identifiable free text. Human review records why a result was published, generalized, withheld or corrected.

**Şanlıurfa example:** For a project about women's and young people's employment, show which barriers/options respondents prioritized, who the consultation was intended to reach, who may be underrepresented, and whether the project owner changed the project scope. It does not establish province-wide opinion or an increase in employment. A later NextResult report can evaluate outcomes with separate evidence.

**Acceptance to design:** a project-linked survey and a standalone institutional survey both produce correctly referenced internal reports; neither becomes public by default; an authorized public snapshot cannot disclose identities via its UI, download or API; a later correction preserves a version trail; findings and the institutional response remain distinguishable from independently measured outcomes. This is analysis only, not a generated or published report.

### Founder clarification: three audience modes for approved report versions

These modes govern distribution of an approved report snapshot; they are separate from the author/editor/reviewer access needed to prepare an internal draft. Select and approve the audience of each snapshot explicitly.

| Mode | Who can read it | Access test |
| --- | --- | --- |
| **Public** | Everyone, without sign-in. | Serve only the separately approved public-safe snapshot. Internal drafts, previous restricted versions and upstream data must remain inaccessible. |
| **Survey participants** | People who completed the exact linked NextVote survey round. | Check a minimal, authorized completion assertion, not the individual's answers. An invitation, an eligible status, a forwarded link or an unfinished response is not completion. For a truly anonymous survey, use this mode only if the system can prove completion without reidentifying the respondent or linking identity to answers; otherwise choose another approved mode. |
| **Restricted by condition or grant** | People satisfying an approved condition, or specific authorized NextID individuals or groups. A valid scope may name one person only. | Verify the approved rule, institution, report version and explicit grants at access time. Conditions may reuse the approved NextVote-style rule builder, but survey eligibility does not automatically grant access to its report. If condition-based and explicit grants are combined, clearly record whether either or both are required. |

No distribution is enabled by default. Restrict listing, search, previews, API and downloads using the same audience rule as the report page; a link alone never bypasses it. Reevaluate revocable grants and live group membership according to the published policy, fail closed on missing verification and audit changes without exposing responses. Audience access does not entitle readers to identities or raw source data; retain the existing content minimization, review and publication controls. No access was granted and no report was published by this analysis.

### Founder clarification: publication timing and visibility window

Publication timing is independent of the three audience modes. A person must satisfy the approved audience rule **and** the report version must be published and within its visibility window.

| Timing option | Proposed behavior |
| --- | --- |
| **After the linked survey closes** | Wait for actual NextVote closure and finalized aggregates for the exact round. Publish the approved snapshot once ready; if approval is still pending, do not make it visible at closure. |
| **At a chosen date and time** | Use the chosen timestamp as the earliest publication point, subject to approval and data readiness. A final survey report cannot publish before its underlying round is closed. |
| **For a chosen date range** | Set an inclusive start and exclusive end in the institution's named time zone. The approved version can be seen only inside the window; remove reader-facing page, search and download access at the end while retaining protected history. An already-downloaded copy cannot be recalled. |

The scheduler should record intended and actual timestamps, approved audience and exact snapshot version. If approval or source readiness misses a start, show the delay; if the window ends first, do not publish automatically outside it. Withdrawal overrides any schedule. Check authorization and timing on every protected serving path, including cached snapshots and downloads; prevent duplicate releases from repeated close events. These rules are analysis only; no schedule or report was created.

### Founder revision: configurable personal-data protection per report version

This revision replaces the earlier blanket anonymization rule. **Audience, publication timing and data protection are separate controls.** Select and approve the protection level for each report version according to its purpose, audience and source restrictions; the strictest applicable rule wins. Start with anonymized content by default.

| Protection level | Proposed handling |
| --- | --- |
| **Anonymized** | Remove or generalize direct and indirect identifiers; aggregate or suppress risky small groups, rare combinations and identifying free text. Review re-identification risk. This is the only level permitted for public reports. Participant-only access uses it by default and does not authorize disclosure of other participants. |
| **Masked / limited detail** | Hide or replace selected fields (for example names replaced by report-local labels); retain only justified details. If people can still be recognized or linked, treat it as personal data, not anonymous. Limit to specifically authorized recipients and approved purposes. |
| **Identifiable restricted internal report** | For a justified case requiring person-level reporting, the specifically authorized person or group may see the approved fields without additional masking. This is not unrestricted access to the source record. An internal designation, group membership or survey completion alone is insufficient; require explicit authorization and approval of the purpose, necessary fields, audience and retention. Never use this level for public distribution. |

Keep identifiers in the originating system where practical; request only the fields permitted for the selected report. Do not reveal hidden fields through exports, API, previews, charts, search cards, attachments, cached responses or earlier versions. Keep the more detailed version separate from a version prepared for broader distribution. Record the approving role, purpose, source, fields, recipients, retention and access audit in the restricted administrative record. Recheck permissions at read time; revoke, correct or withdraw when needed. NextID identity and NextVote completion checks do not automatically authorize access to report subjects' data. Review applicable institutional privacy requirements before any real identifiable release. This change is analysis only, not legal advice, a permission grant, data access or publication.

### Founder clarification: automatic and on-demand generation in one report center

**NextReport is the common report center.** It owns request intake, templates, generation orchestration, saved report versions, review and delivery. NextResult owns assessment, indicators and conclusions; NextData is the governed way to find and access authorized source datasets. Moving a report request to NextReport does not move source ownership or independent outcome validation there.

| Generation mode | Operation |
| --- | --- |
| **Automatic** | An authorized owner configures a versioned template and approved source, purpose, scope and trigger (scheduled or supported event). Generate or refresh a draft when the trigger and input-quality conditions are met; retries must not create duplicates. Log the run and data revisions. Missing or stale input produces a visible warning or blocks the report, not artificial zeros or false verification. |
| **On demand** | An authorized analyst selects a project or other subject, data sources, period, indicators and allowed filters, then requests a report or an evaluation-backed report. Validate permissions and definitions before running. Store reproducible choices and source versions and keep clearly labeled drafts or reviewed conclusions separate. |

Both modes apply the same audience, timing, privacy and approval rules. **Generation is not publication.** NextReport may describe software feedback, support experience, survey opinion or reviewed outcome findings in distinct sections. It must not turn NextSupport satisfaction, NextVoice feedback, or NextVote opinions into verified impact simply because they were combined into a report. For a human-benefit report use a reviewed NextResult finding (or label it as unverified/planned); for a descriptive report use authorized, minimized data via NextData. Test that automatic and on-demand generation using the same inputs produces equivalent measure definitions, hides unauthorized fields, records lineage and creates no public release without approved publication policy. Analysis only; no job, data access or report was created.

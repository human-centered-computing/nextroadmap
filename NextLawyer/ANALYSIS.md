# NextLawyer — human-centered lawyering module analysis
**Analysis ID:** NLAW-01 / rev 0.1 · **Date:** 2026-12-07 · **State:** Proposed / research and planning only · **Priority:** P2 discovery, with P0 confidentiality and professional-ethics prerequisites before any prototype.

**Implementation repository:** None established or requested by this analysis. **Accountability:** qualified lawyer / legal practice owner and independent legal, privacy, accessibility and security reviewers to be named. **AI assistance:** drafting this proposal; no independent professional approval yet.

## 1. Human need, goals and non-goals
**Affected people:** clients seeking legal services, qualified lawyers, legal assistants working under supervision, people facing language, disability, financial, geographical or digital barriers, and people whose private data may appear in legal files.

**Need:** help clients understand legitimate options and preserve agency while supporting lawyers in source-grounded research, evidence organization, document preparation and timely, accurate communication. Potential benefits include comprehension, fewer administrative mistakes, time/cost transparency and easier access; these are research goals, not observed outcomes.

**Non-goals:** unlicensed legal services; direct-to-consumer legal advice without a qualified human; judicial prediction or win scoring; deciding legal merits, rights or guilt; autonomous filing or time-limit determination; court-account credential management; client-data publication; indiscriminate AI training.

## 2. Directly observed state, evidence and gaps
- [NextAgora Human-Centered Law topic](https://github.com/human-centered-computing/nextagora/tree/main/NextDiscussion/human-centered-transformation-architecture/human-centered-law) and its [Access to Justice discussion](https://github.com/human-centered-computing/nextagora/tree/main/NextDiscussion/human-centered-transformation-architecture/human-centered-law/access-to-justice) were reviewed on 2026-12-07. Their discussion emphasizes understandable notices, synthetic comparison and lawyer review; neither is software validation.
- [NextAgora PR #26](https://github.com/human-centered-computing/nextagora/pull/26) proposes the **Human-Centered Lawyering** conceptual document, 25 questions, evidence workspace, idea and synthetic-only pilot. At the time of this document, the PR must be reviewed separately; a PR link does not establish a main-branch merge.
- [NextLife NextAI analysis](../NextAI/ANALYSIS.md), [NextShield](../NextShield/ANALYSIS.md), [NextEthics](../NextEthics/ANALYSIS.md) and [NextRoadmap design](../NextRoadmap/ANALYSIS.md) describe proposed shared primitives. They are not proofs of deployed secure attorney workflows.
- Targeted organization repository-name search for “nextlawyer” on 2026-12-07 returned **no matching repository**; this is not an exhaustive independent inventory of all code. No operational NextLawyer runtime, pilot data, validated case ingestion, secure storage, licensed legal data integration, actual human-benefit metrics or production permissions were verified.
- Current legal-source inventory: [TBB professional rules](https://www.barobirlik.org.tr/meslek-kurallari), [TBB advisory AI guidance announcement (2026)](https://www.barobirlik.org.tr/Haberler/tbb-avukatlikta-yapay-zeka-kullanimina-liskin-tavsiye-rehberini-yayimladi-86648), [KVKK lawyers' professional-data-processing guide announcement](https://www.kvkk.gov.tr/Icerik/8990/avukatlarin-mesleki-faaliyetlerinde-kisisel-verilerin-korunmasina-iliskin-uygulama-rehberi-yayimlandi), [ABA Formal Opinion 512](https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf), [OECD people-centred justice recommendation](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0498) and [CEPEJ AI ethical charter](https://www.coe.int/en/web/cepej/cepej-european-ethical-charter-on-the-use-of-artificial-intelligence-ai-in-judicial-systems-and-their-environment). US ethical opinions are comparative only; foreign instruments are not substitutes for current binding Turkish law.

**Unresolved:** legal authority and roles for each practice environment, current official legislation and exact procedural versioning, professional secrecy and lawful processing basis by workflow, retention, third-party providers and transfer controls, model licensing and costs, infrastructure and integration permission.

## 3. Alternatives, reuse and open-source assessment
| Alternative | Benefit | Risks / decision gate |
| --- | --- | --- |
| No new application: training, plain-language templates and verified checklists | Minimum integration, cost and confidentiality exposure | Benchmark this first; may be sufficient |
| Existing authorized case-management tool | Avoid duplicate matter lifecycle | Inventory exact product, deployment boundary, licensing, maintenance, export/API, secrets, segregation and service terms |
| NextLife thin NextLawyer workflow over shared APIs | Consistent identity, AI, documents, logging and benefit assessment | Preserve independent module autonomy, least privilege, no cross-database access and explicit review |
| New stand-alone case-management product or Core adaptation | Deeper fit to legal workflows | Higher maintenance/security/licensing cost; evaluate only after a source and architecture inventory |

No upstream software, version, dependency license, patch history or financial cost has been verified; no Core or vendor selected. First compare no-build and lawful reuse. Record a human-approved ADR before implementation.

## 4. Proposed product boundary and architecture
NextLawyer **owns** legal matter metadata, case lifecycle, conflict-check workflow, counsel approval gates, legal-source provenance, draft review state and client-facing matter explanations. Do not centralize full client documents in NextPerson or replicate them in generic logs, AI chat history or NextAgora.

**API-only integrations:** NextID + NextRole for authenticated users/roles and matter-scoped rights; NextDocs/NextStorage for protected documents and encryption/retention, accessed through scoped APIs; NextSearch for permitted document/legal-reference queries; NextAI for optional grounded assistance (with NextShield and privacy gates); NextFlow + NextTask for controlled workflows and reminders; NextApproval for attributable lawyer review steps (without mistaking product approval for legal authority); NextLog + NextAudit for minimal metadata-only accountability; NextNotify/NextMessage for privacy-filtered status; NextVoice + NextResult for consented, aggregated human outcomes; NextEthics for scoped privacy/ethics referrals; NextMonitor for independent service state, not as a runtime dependency.

**Hard boundaries:**
- Two layers: public educational discussion and restricted client/matter workspace. Public NextAgora contains only invented/approved de-identified non-confidential examples.
- Institution/office and **matter-level** data isolation, role-based permissions and case-team need-to-know; conflict-of-interest workflows require appropriate restricted checks rather than exposing the other client's details.
- AI is opt-in per validated policy and matter. Keep source/citation links, model and prompt version, redaction status and lawyer approval; never assume a third-party model is entitled to client content.
- Deadlines: show source, triggering event, jurisdiction, uncertainty and reviewer; only lawyer-verified entries become authoritative. Failed legal source checks block finalization. No unsupervised submission, signature, filing, service of process or access to UYAP.
- Record identifiers and timestamps in logs, not protected prompt text, parties' identity, underlying evidence or confidential legal strategy. Enforce retention, deletion/hold, encryption, recovery, access review, audit and incident escalation.
- Support English canonical technical documents and Turkish/German/Arabic UI as appropriate. For Turkish law, actual legal source text and professional terminology require qualified local validation; translation cannot silently change legal meaning.
- Use interoperable schema and export, versioned APIs, circuit breakers, offline/AI-disabled review mode and tested backup/recovery. No shared DB, mandatory NextAI dependency or hidden permission escalation.

See [Architecture](ARCHITECTURE.md) and [Requirements](REQUIREMENTS.md).

## 5. Proposed sequence, responsibility and dependencies
| Stage | Deliverable | Required decision |
| --- | --- | --- |
| P0-A Professional/rights gate | Turkish professional responsibility and privacy matrix, conflict-handling model, threat model, allowed data flows | Qualified lawyer + independent privacy/security review |
| P1-A Baseline and options | Existing tool/process inventory, no-build comparison, technical and operating costs, supported jurisdictions | Human owner approves design scope |
| P1-B Detailed contracts | Matter roles, legal source metadata, citation quality checks, permissions, approval and API failure behavior | Reviewed ADR and NextLife API compatibility |
| P2-A Synthetic evaluation | Fictional case packets, blind lawyer checks, accessibility assessment and time/cost comparison | Separate prototype authorization; no real files |
| P2-B Decision and follow-up | Benefits/harms/uncertainty report, corrective work or stop decision | Independent validation and institution-specific release authorization |

**Dependencies:** NextID, NextRole, NextDocs, NextStorage, NextSearch, NextAI/NextShield, NextLog, NextAudit, NextFlow, NextTask, NextEthics, NextResult. Verify each API implementation rather than treating the linked analysis as a running feature. Owner, funding, milestones and implementation repository are unassigned.

## 6. Acceptance and human-centered impact
**Safety gates:** zero tolerated known unauthorized disclosures in the synthetic test; unverified or fabricated legal authorities must not reach lawyer-finalized output; all alleged facts trace to verified evidence or explicit client allegations; lawyer signs off on deadlines and action. Simulate hostile documents, cross-matter retrieval attempts, redaction failure, outdated law, conflicting precedents, denied permissions, model outage and restoration. Stop upon confidentiality breach or uncontrolled legal action.

**Comparative benefit:** benchmark against manual practice + conventional templates: lawyer time including verification and correction, precision of cited legal authorities, factual errors, comprehension for users, accessible alternatives, financial/compute cost, representation equity, control and redress. Pre-register numerical targets and statistical assumptions with a qualified reviewer **before** a pilot. No measured benefit is asserted. Differentiate expected, observed and independently verified benefit in NextResult; include harms, exclusion, disagreement and failure cases.

## 7. Human review, decisions and open questions
**Decision:** Documentation for consideration only; no production authorization, actual-client intake or external procurement. Accountable lawyer, product owner, independent reviewers, legal jurisdiction scope, processing ground, retention, providers, source/version licensing, UYAP access rules and human-benefit threshold remain unassigned or unresolved. AI assistance acknowledged. Re-review this exact revision before implementation and maintain historical reasons and dissent.

[Full public proposal](https://github.com/human-centered-computing/nextagora/pull/26) · [NextLawyer question list](https://github.com/human-centered-computing/nextagora/blob/docs/nextlawyer-human-centered-lawyering-20261207/NextDiscussion/human-centered-transformation-architecture/human-centered-law/human-centered-lawyering/NEXTLAWYER-QUESTIONS.md) · [Central work list](../NextRoadmap/WORK-LIST.md).

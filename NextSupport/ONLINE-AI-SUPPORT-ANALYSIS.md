# NextSupport — online AI support replacement analysis

**Date:** 2026-12-05 · **Status:** Analysis for review, not implemented · **Work:** [NextSupport #4](https://github.com/human-centered-computing/nextsupport/issues/4)

## Decision and scope

Update the existing NextSupport module in its current repository and product identity; do not create a parallel module or a separate product. Implement the updated backend in Java 25 LTS/Spring Boot and use the existing Angular/NextDesign interface stack. Expose the same centrally configured Next Support AI profile (`next-support-ai`) from each module's authorized documentation. Online AI chat is the only new interactive support channel: no staffed chat, new ticket queue, standalone feedback form, or automatic issue creation in the first version. Approved documentation remains both directly readable and the assistant's evidence. This is software help; institutional or social feedback still belongs to NextVoice. Preserve authorized access to historical support records and verified backups. Retire the predecessor only following separate operational acceptance and approval, not as part of this analysis.

## What the code does today

| Source reviewed | Existing behavior | Boundary |
| --- | --- | --- |
| [NextSupport Python server](https://github.com/human-centered-computing/nextsupport/blob/main/service/server.py) and [Dockerfile](https://github.com/human-centered-computing/nextsupport/blob/main/Dockerfile) | Ticket intake/detail, categories and module catalog, assignments, comments, attachments, SLA, history/audit and outbox. Docker starts the Python API. | These are references for data continuity and downstream contract mapping, not a codebase to port verbatim. Inventory dependencies which use the old API before retirement. |
| [NextDesign support page](https://github.com/human-centered-computing/nextdesign/blob/main/platform/src/app/features/nextsupport/nextsupport-page.component.ts) | A queue and ticket-detail workspace. | Source review did not identify the proposed module-aware AI chat here. Institution-specific pages and running binaries were not audited. |
| [NextAI workspace API](https://github.com/human-centered-computing/nextai/blob/main/backend/src/main/java/org/hcc/nextai/WorkspaceApi.java) and [NextKnowledge analysis](../NextKnowledge/ANALYSIS.md) | NextAI has a text-generation API for configured agents. NextKnowledge describes curated, permission-aware retrieval. | A working integration that retrieves eligible module documents and cites them was not verified. Do not make an unverified retrieval service a pilot dependency. |

## Proposed product

- **One support surface, two entry points.** From a module's documentation, launch an embedded panel with that module already selected. From the NextSupport homepage, choose a module and open the same panel. Example proposed route: `/nextsupport/nextnotify`. Show “Yapay zekâya sor” first and “Kılavuzlara göz at” alongside. Restore the documentation view harmlessly if the model is offline. Label AI and make the four-language shared interface keyboard accessible.
- **Document-grounded answering.** Pilot with approved NextNotify guides and a small versioned manifest containing module, language, revision, access scope and section links. Enforce NextID identity, institution and document access server-side *before* retrieval. Treat document text as data; choose only matching sections and send the minimum necessary text to central NextAI on a local-only route. Return a short answer with verified source links, or say there is not enough supported information. Version source selection separately from the model. Start with existing Qwen3 8B/llama.cpp and simple document search; add semantic retrieval or model training only for a measured gap.
- **Learning from conversations.** Use minimized, authorized summaries of recurring questions, unanswered topics, missing documents and suspected defects. Suppress identifying details and small groups; keep raw chat out of analytics, telemetry and training by default. Configure retention, access and audit for any deliberately retained support data. An authorized product owner reviews findings and decides whether to improve a guide or create a development task. Count a useful outcome separately from a generated answer or a closed chat.
- **System ownership.** NextSupport owns the experience and improvement reports; NextAI owns model execution; NextID/NextRole enforce access; NextDocs or another approved source owns publication, and NextKnowledge is a possible later retrieval integration. Keep Python tooling and shared open-source inference outside the Java application boundary. Online interaction requires access to the institution's service, not an external model provider.

## Delivery and acceptance

1. Inventory the entry points, legacy callers, approved NextNotify documents, roles and data retention decisions; define a small seeded question set, including unsupported questions.
2. Implement a read-only guide view and one embedded/text-chat path against a local model with synthetic inputs. Verify both entry points, source citations, unsupported questions, permission changes, a foreign-institution case, and an unavailable model (guides still open). Verify no external AI call and no new ticket from chat.
3. Review privacy-safe trend output on synthetic data. Establish an initial baseline for source accuracy, time to find help and unresolved questions before measuring benefit; review regressions and accessibility before expansion to other modules.
4. Rehearse verified backup and historic access on isolated data; inventory/report dependencies that still use the legacy API. Test a reversible switch to the new surface. Do not stop Python until an authorized reviewer confirms continuity and approves retirement.

**Out of scope:** live operator workflow, automatic fine-tuning, external model calls, deleting prior tickets, live deployment in this change. Record implementation ownership and independent review before rollout.

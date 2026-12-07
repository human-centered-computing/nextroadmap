# NextLawyer — proposed independent module architecture
**ID:** NLAW-ARCH-v0.1 · **Status:** Conceptual only. No implementation or API deployment.

## Service boundaries
| Concern | Proposed owner | Rule |
| --- | --- | --- |
| Matter and engagement state; lawyer review gates | NextLawyer | Canonical matter metadata and signed-off action status; never autonomously represent |
| Organization/identity/authorization | NextID + NextRole | Signed/authenticated claims with matter-scoped authorization; NextLawyer still performs policy checks |
| Protected file objects | NextDocs + NextStorage | Restricted storage and retention; only opaque references in routine events |
| Permitted search | NextSearch | ACL-filtered retrieval; no unauthorized cross-matter results |
| AI inference | NextAI + NextShield/NextEthics policy | Optional, provider-neutral, evaluated and denied on missing permitted data route |
| Tasks, process, notifications | NextTask + NextFlow + NextNotify/NextMessage | Time triggers are proposals until lawyer-reviewed; no sensitive notification body |
| Audit and operations | NextLog + NextAudit + NextMonitor | Metadata-only audit; independent health without business logic coupling |
| Evaluation | NextVoice + NextResult | Aggregate or permission-reviewed outcome evidence with explicit privacy boundaries |

## Candidate records (not DB schema)
`Matter`: institution_id, matter_id, practice_area, jurisdiction, created_by, assigned_counsel, engagement_status, access_policy_id, retention_profile_id, conflict_clearance_reference; no client identity in generic logs.

`SourceReference`: source_id, publisher, authority_level, citation, jurisdiction, source_url, effective_from/to, retrieval_time, verified_by, verified_at, content_hash, access_classification.

`EvidenceReference`: matter_id, evidence_id, protected_document_ref, provenance, asserted_fact_id, status (alleged/corroborated/contradicted/unknown), access_level, reviewer.

`DraftReview`: matter_id, draft_id, provenance_refs, legal_source_refs, model_provenance_if_used, reviewer, revision, review_status, rejection_reason, signed_off_at. Approval cannot be inferred from an AI confidence score.

`DeadlineCandidate`: matter_id, trigger_evidence, rule_source_id, jurisdiction, calculation_note, uncertainty, lawyer_verified_at; no authoritative reminder before verification.

## API principles
- Possible versioned endpoints after design authorization: `/api/v1/matters`, `/api/v1/matters/{matterId}/timeline`, `/api/v1/matters/{matterId}/research`, `/api/v1/matters/{matterId}/drafts`, `/api/v1/matters/{matterId}/reviews`. These are **examples**, not implemented contracts.
- Check institution, matter, client confidentiality classification and action permissions server-side on every request. Use scoped, expiring identities for service-to-service access; never reuse court portal credentials or let AI grant roles.
- Idempotent task/events, bounded retries, timeouts, distributed trace identifiers without personal data, recoverable failure and explicit unknown status. Reject unsafe defaults when a required audit or permission check fails.
- Matter storage and AI working context separated by design; prevent indexing, vector-store persistence, cache sharing or training on privileged material without explicit lawful basis and authorized policy.
- Encrypt in transit and at rest, isolate keys and backups, plan secure disposal and legal hold. Threat model prompt injection via adversarial documents and poisoned legal sources.
- No NextAI, NextMonitor or other optional application may become the required operational control plane for core lawyer approval.
- Court/UYAP connectors are **out of scope** until verified legal authority, official interface rules, human consent/authorization and explicit independent implementation approval.

## Verification checklist
Cross-matter search and IDOR, wrong-tenancy claims, malicious attachment prompt injection, legal-source drift, fake case citation, bad deadline, disabled model, offline mode, audit failure, sensitive log propagation, unauthorized recipient, retention/hold conflict and restoration. Publish only aggregate or synthetic test evidence.

[Analysis](ANALYSIS.md) · [Requirements](REQUIREMENTS.md) · [Discussion](https://github.com/human-centered-computing/nextagora/pull/26).

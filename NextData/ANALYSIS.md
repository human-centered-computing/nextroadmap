# NextData — current state and future analysis

- Plan ID: NDATA-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P2 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextData) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextData) · [postgres/postgres](https://github.com/postgres/postgres)

## What and why
Structured data, metadata and governance. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Personal workspace reference; no separate Core found. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** PostgreSQL, OpenAPI, NextIntegration and NextSearch adapters; no generic platform selected.
- **HCC-specific work:** Data catalog, data provenance/ownership, consent, access classification, schema migrations.
- **Dependencies:** NextIntegration, NextRole, NextAudit. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Cross-tenant access denied and lineage retrievable; track data quality and manual reconciliation. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

## 2026-12-04 — shared data foundation for NextLife and authorized external systems

**Founder direction:** NextData is the shared data and analytics access foundation for NextLife and authorized external systems. NextResult uses it to obtain evidence; NextReport can use authorized descriptive data or reviewed findings. This is a logical access and governance boundary, **not** a requirement to copy every raw record to one database or grant every module access to all datasets.

### Ownership and access patterns

| Part | Proposed responsibility |
| --- | --- |
| Source modules and external systems | Keep authoritative transactions, raw feedback/answers and correction duties. Publish only approved, versioned data contracts or permitted exports. |
| NextData catalog and access | Register dataset purpose, source and owner, institution, schema and version, field units and definitions, freshness, coverage, sensitivity, permitted uses, access policy, retention and lineage. Provide a scoped way to discover and obtain only permitted data. |
| NextData analytics storage, where justified | Start with governed source queries or minimal curated snapshots. Materialize aggregates or bounded records only when repeatability, latency or volume warrants it. Preserve source/revision and correction/withdrawal links. Any warehouse or larger platform follows measured need and separate approval. |
| NextResult / NextReport | NextResult assesses evidence and human outcome; NextReport composes and delivers reports. Keep report creation distinct from publication. Apps do not bypass source restrictions through a generic API, export, cached snapshot or cross-source join. |

### First analytical use case: human benefit of existing software

| Data product | Source and intended meaning |
| --- | --- |
| Software-experience and technical-help feedback | NextSupport; distinguish experience of using software from experience receiving help. |
| Individual institutional issues and solution feedback | NextVoice; keep substantive experiences and versioned self-reports separate from support satisfaction. |
| Survey aggregates | NextVote; preserve eligible or invited cohort, response coverage, question revision and opinions as opinions. Do not join person-level answers or secret ballots to identifiable sources. |
| Delivery and measured use/outcomes | NextProject/NextTask and authorized institutional/system measurements; releases/tasks establish interventions only. Track success rate, task time, errors and accessibility or other relevant measures separately when available. |

**Proposed flow:** Register approved sources → select an explicit evaluation purpose and module/version/period → apply institution and field/row access limits → validate definitions, coverage and freshness → return minimized, versioned data products, provenance, and missing/withheld/stale flags → NextResult evaluates or NextReport creates an authorized descriptive report. Do not infer permissions from the catalog, use broad shared credentials, or silently fill missing values. Make user and service access auditable; propagate source revisions, withdrawals and approved retention/deletion to dependent data products and flag affected report versions for review.

**First-slice acceptance:** with synthetic data from the three feedback/survey modules, prove that metric definitions and sources remain distinct; that a report or assessment can reproduce the approved snapshot; that another tenant and an unauthorized analyst cannot query or infer protected data; that stale, missing and corrected inputs are visible; and that ordinary operational modules remain usable if analytics is unavailable. No external procurement, data transfer, database choice, privileged access or implementation is authorized. The independent NextData repository currently documents a scaffold; no shared data platform has been verified.

### Founder clarification: one data access gateway, scoped identity and NextLog audit

Treat NextData as the institution's shared data discovery and access point for NextLife modules and approved external sources. A dataset can be cataloged even when it remains in a source system and is only available to certain audiences. NextIntegration and approved connectors provide external connectivity; they do not grant access or become authoritative owners. Use live source retrieval, approved snapshots or curated aggregates according to the dataset contract rather than copy everything by default.

| Requester | Identity and authorization |
| --- | --- |
| Person | NextID establishes the person; NextRole defines allowed data actions. NextData enforces dataset, institution, operation, applicable purpose and row/field restrictions before execution and output. |
| Group member | Resolve membership from the authoritative NextID group (or an explicitly approved source) and apply the NextRole mappings in the same institution. A group is a way to grant policy, not an identity that performs reads. Revocation removes access under the defined recheck policy. |
| Software / API client | Give each software service its own authenticated workload identity and narrow API scopes, separate from a human login. Distinguish acting independently from acting on behalf of a person; delegated access must not exceed either applicable authority. External connector credentials do not become visible to callers. |

Keep access denied by default. Treat discovery, read, approved export, connector administration and permission changes as separate actions. Preserve source-side restrictions and enforce them on cached data, joins, filtering and derived exports too. A permission for one dataset is not permission to reidentify people by joining it with another. Warn about or block bulk exports and sensitive access as required by the approved policy; do not create a parallel permission authority in NextData.

**NextLog audit contract:** record attributable allowed and denied data-access actions, exports and policy/connector changes with time, institution, authenticated actor or workload, delegated actor where applicable, dataset/reference, operation, decision, policy version and correlation ID. Do not log record payloads, report responses, credential values or arbitrary raw queries containing personal data. Restrict log access, apply retention, and deliver events reliably with idempotent retries and alerting on gaps. Define outage behavior in advance; sensitive operations must not proceed if their mandatory audit event cannot be committed durably. [NextLog](../NextLog/ANALYSIS.md) stores events; NextAudit may verify evidence independently.

**Acceptance to design:** human, group and workload using one gateway each see only their authorized scope; removing membership or revoking a client blocks access according to policy; a permitted query and prohibited export are logged without disclosing records; connector outage and logging interruption do not grant access or silently lose required audit evidence. Analysis only; no new credential, grant, external integration or data access.

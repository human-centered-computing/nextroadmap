# NextPerson — current state and future analysis

- Plan ID: NPER-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextPerson) · [Personal Core](https://github.com/muratdelen/NextPerson-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextPerson) · [postgres/postgres](https://github.com/postgres/postgres)

## What and why
Privacy-aware person information and lifecycle. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Core placeholder with no selected license. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Native Spring/PostgreSQL with NextID references; no duplicate credential store.
- **HCC-specific work:** Minimal profile, self-correction, consent/legal basis, relationship/privacy separation and data retention.
- **Dependencies:** NextID, NextOrg, NextRole. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Authorized access only and correction/export/deletion as applicable; measure profile maintenance burden. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

## 2026-11-29 clarification — proposed consolidation (historical analysis)

The founder clarified that basic person profiles belong within [NextID](../NextID/ANALYSIS.md), not a separate active NextPerson module. This prior proposal is retained as historical evidence and a requirements source; no standalone implementation is proposed by the current analysis. NextOrg owns institutional positions/relationships; NextRole owns scoped permissions; sensitive domain-specific records remain with their authorized domains. Preserve privacy, correction and retention requirements in the responsible owners' plans. [NextHuman](../NextHuman/ANALYSIS.md) is an independent human-centered AI structure, not a person directory. No repository deletion, migration or implementation is authorized. Pending roadmap review.

**Türkçe:** Temel kişi profili NextID içindedir; bağımsız etkin NextPerson modülü önerilmez. Bu analiz geçmiş gereksinim ve kanıt olarak korunur. Kurumsal konum/ilişkiler NextOrg, yetkiler NextRole kapsamındadır. Hassas alana özgü kayıtlar yetkili sahiplerinde kalır. NextHuman kişi dizini değil, bağımsız insan merkezli yapay zekâ yapısıdır. Depo silme, taşıma veya uygulama yetkisi yoktur. Yol haritası incelemesi beklenmektedir.

# NextID — current state and future analysis

- Plan ID: NI-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextID) · [Personal Core](https://github.com/muratdelen/NextID-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextID) · [Existing roadmap](README.md) · [keycloak/keycloak](https://github.com/keycloak/keycloak) · [postgres/postgres](https://github.com/postgres/postgres)

## What and why
Identity, SSO and account lifecycle. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Existing Keycloak fork and separate NextID distribution; see detailed reference below. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Keycloak (Apache-2.0), PostgreSQL; keep existing Core, product, and upstream separate.
- **HCC-specific work:** Institution-specific realm mappings, data migration/validation, themes, localization, extensions, stable human/workload identity and revocation.
- **Dependencies:** NextRole, NextOrg, NextPerson, NextLog. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Reference implementation: upstream → Core → localized product

- Original upstream: [Keycloak](https://github.com/keycloak/keycloak).
- [muratdelen/NextID-Core](https://github.com/muratdelen/NextID-Core) is the actual Keycloak-derived source tree; [LICENSE.txt](https://github.com/muratdelen/NextID-Core/blob/main/LICENSE.txt) contains Apache-2.0. [sync-upstream.yml](https://github.com/muratdelen/NextID-Core/blob/main/.github/workflows/sync-upstream.yml) fetches upstream and prepares a regular synchronization pull request, not proof that each update is safe.
- [muratdelen/NextID](https://github.com/muratdelen/NextID) is a separate customized distribution. Its [themes](https://github.com/muratdelen/NextID/tree/main/themes/nextid) cover login, account, administration and email; [realm-config](https://github.com/muratdelen/NextID/tree/main/realm-config) contains realm/access model configuration and import tooling; [identity/nextid](https://github.com/muratdelen/NextID/tree/main/identity/nextid) includes a Dockerfile and extensions. Docker Compose combines its image, PostgreSQL and the theme. The product has a NOTICE identifying Keycloak and its Apache license; no root LICENSE was found in the product repo, so explicitly verify licensing of the product's own material before redistribution.
- Observed a documented image-name variation between README/Compose and institutional setup instructions; reconcile registry image ownership, pin a verified tag/digest and reproduce upgrades before deployment. Inspect actual fork delta, source provenance, theme accessibility, translations, configuration templates and security before migration. Do not assume real deployment, data migration or live authentication has been validated.
- This is Murat's established adaptation pattern: take a suitable open-source upstream into a separately maintained Core, retain original provenance and synchronizable history, customize via the product's data/configuration, extension and UI/localization layers, then package the product. Apply selectively; a native product need not fork anything. Reference for all adoption analyses: [Core and product policy proposal](../NextLife-Framework/CORE-PRODUCT-ANALYSIS.md).

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Successful SSO and denied expired/revoked sessions; rollback and upgrade on synthetic accounts; measure login completion time and accessibility. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

## Founding product update — 2026-11-27

The human maintainer authorized an independent [NextID product repository](https://github.com/human-centered-computing/nextid), and made it and [NextOpenSource](https://github.com/human-centered-computing/nextopensource) public. The shared [NextID-Core](https://github.com/human-centered-computing/nextopensource/tree/857048365d9a5265f43c10c0f1611409c00233ee/Core/NextID-Core) is now the pinned product build source. [Product PR #1](https://github.com/human-centered-computing/nextid/pull/1) contains the bilingual product README, Docker distribution, localized theme resources and synthetic pilot configuration. Target registry: `ghcr.io/human-centered-computing/nextid`. Build and smoke-test evidence: [Actions run](https://github.com/human-centered-computing/nextid/actions/runs/45966635402). This updates the historical initial-analysis status; a reviewed foundation is in progress, not a verified service, published image, migrated identity data or production deployment. The remaining human-benefit and independent security acceptance gates are unchanged.

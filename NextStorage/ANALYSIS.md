# NextStorage — current state and future analysis

- Plan ID: NST-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P0 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextStorage) · [Personal Core](https://github.com/muratdelen/NextStorage-Core) · [Personal app workspace](https://github.com/muratdelen/NextLife/tree/main/apps/NextStorage) · [Existing roadmap](README.md) · [minio/minio](https://github.com/minio/minio) · [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) · [deuxfleurs-org/garage](https://github.com/deuxfleurs-org/garage)

## What and why
Protected object storage and delivery. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Core republishes MinIO image; upstream main repository archived April 25, 2026. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** Compare SeaweedFS (Apache-2.0) and Garage (AGPLv3); retain MinIO only as reviewed migration baseline. https://github.com/minio/minio ; https://github.com/seaweedfs/seaweedfs ; https://github.com/deuxfleurs-org/garage
- **HCC-specific work:** S3 provider adapter, per-object authorization, encryption/retention and versioned export/restore; no blind image mirroring.
- **Dependencies:** NextID, NextRole, NextArchive. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
S3 contract, presigned access, multipart, version/lifecycle, recoverability and migration equivalence; measure reliability and storage overhead. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

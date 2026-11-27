# Core–product open-source adaptation analysis
- Plan ID: NLF-A02
- Status: Proposed / analysis only, 2026-11-27.
- Owner: HCC human maintainer; independent review and implementation authorization pending.

## Existing approach and evidence
Murat's existing practice is verified in [NextID analysis](../NextID/ANALYSIS.md): original upstream → separately maintained personal Core repository preserving its source history → product distribution and localization (data and configuration, identity/access, UI, themes, extensions) → versioned packaging. Core is not automatically the product. An independent native product is not required to use a third-party fork. The [Core catalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/Core/README.md) links three pinned references (NextID, NextRole, NextLog); this is not source migration or deployment. The 21 personal Next*-Core repositories discovered include upstream forks, distributions, native code and README-only placeholders; public visibility does not establish an open-source license.

## Proposed analysis method
1. Determine user need, required capability, outcome and limitations; reuse an existing Core where suitable, evaluate an upstream alternative if it is not.
2. Document upstream repository, candidate release/commit, license/NOTICE/third-party notices, model/data/asset licenses, community vs paid features, vulnerabilities, maintenance horizon and original author credit. Do not claim license compatibility without review.
3. Decide among native development, unchanged upstream service via contract, Core fork with minimal patches, supported extension/adapter, or product distribution. Record tradeoffs and why selected; never force all modules into the same architecture.
4. Keep localizable product design/data migrations distinct from upstream. Retain attribution/history; record upstream vs HCC modifications and actual human/AI contributions.
5. Pin tested release and image digest; use reviewed synchronization PRs, reproducible build, dependency/SBOM checks, contract/regression/security/accessibility tests and upgrade/rollback evidence. No automatic merge or production deployment. No rebranding against applicable license or copying existing proprietary UI.
6. Use NextDeveloper for coordination, NextCode for revisions, NextContribution for attribution, NextAudit for independent evidence, NextResult for actual human outcomes. Keep GitHub first and portable; future local operation is separately authorized.

## Immediate risks (verified upstream sources)
- [MinIO](https://github.com/minio/minio) archived on 2026-04-25; compare [SeaweedFS](https://github.com/seaweedfs/seaweedfs) and [Garage](https://github.com/deuxfleurs-org/garage) before choosing S3 backend. See [NextStorage](../NextStorage/ANALYSIS.md).
- [Open WebUI license](https://docs.openwebui.com/license/) adds branding restrictions starting v0.6.6; do not assume freely rebrandable. Own product UI and provider-neutral [Spring AI](https://github.com/spring-projects/spring-ai) adapter are candidate route. See [NextAI](../NextAI/ANALYSIS.md).
- [Promtail EOL](https://grafana.com/docs/alloy/latest/set-up/migrate/from-promtail/) on 2026-03-02; evaluate supported collectors. See [NextMonitor](../NextMonitor/ANALYSIS.md).
- Backstage is a developer portal; the separate NextDeveloper factory must own task and independent delivery control. ThingsBoard is IoT-oriented, not automatically the general business workflow engine. Compare Flowable and Temporal by use case, without duplicating approval state.
- README-only unlicensed personal repos are not reusable licensed source; verify and document rights before any copy/release.

## Architecture and acceptance
Maintain this method as the cross-project reference, not a single portfolio analysis replacing per-project records. English canonical, localization in products. Proposed default stack for native JVM services: Java/Spring Boot, PostgreSQL, versioned APIs/events, provider-neutral storage/identity; use Angular only when suited to the existing product. No mandatory new service for every domain. Record approved alternatives, permission boundaries, costs, review and tests individually. Only a reviewed artifact may be verified, never infer runtime success from a planning merge. No new repository, visibility, migration, purchase, code modification or release is authorized.

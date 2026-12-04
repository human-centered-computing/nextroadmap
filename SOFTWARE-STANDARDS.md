# Software Standards

**Scope:** NextLife, across institutions and modules. **Last checked:** 2026-12-04. This file defines platform defaults and dated version evidence, not versions verified on a running host. Existing installations keep their reviewed pins until their migration is tested and approved.

| Purpose | Observed project baseline | NextLife default / migration target | Latest stable upstream at check date | Official source |
| --- | --- | --- | --- | --- |
| Backend language and JDK | Java 21 for most inspected Java modules; NextLog already targets 25 | **Java 25 LTS**; prefer Eclipse Temurin **25.0.5.1** for the compatible build/runtime distribution and pin the tested image | Java **27.0.1.1** is latest stable (non-LTS); Java **25.0.5.1** is the latest verified 25 LTS patch | [Oracle Java Downloads](https://www.oracle.com/java/technologies/downloads/), [Eclipse Temurin support](https://adoptium.net/support/) |
| Shared web frontend | Angular core **21.2.17**, NextDesign CLI **21.2.15** | **Angular 22.3.2**, with compatible CLI, Material/CDK, Node.js and TypeScript verified together | **22.3.2** | [Release](https://github.com/angular/angular/releases/tag/v22.3.2), [compatibility matrix](https://angular.dev/reference/versions) |
| Relational database | NextDeveloper pilot pins **PostgreSQL 17** by image digest; its exact running patch is not established here | **Proposed production default: PostgreSQL 18.7** after compatibility checks; retain 17 for unvalidated upgrades, and evaluate 19 separately | **19.0**; the maintained 18 line is **18.7** | [PostgreSQL supported versions](https://www.postgresql.org/support/versioning/) |
| Java build and dependencies | NextDeveloper Docker build pins **Apache Maven 3.9.9** | **Maven 3.10.2** as the migration target; pin Maven Wrapper and build image after testing Java and plugin compatibility | **3.10.2**; Maven 4 release candidates are not stable | [Apache Maven downloads](https://maven.apache.org/download.cgi) |

Baseline references: [NextLife technology inventory](NextLife-Framework/TECHNOLOGY-INVENTORY.md), [NextDeveloper Maven/Docker build](https://github.com/human-centered-computing/nextdeveloper/blob/main/Dockerfile), [NextDeveloper PostgreSQL selection](https://github.com/human-centered-computing/nextdeveloper/blob/main/compose.yaml), [NextDesign lockfile](https://github.com/human-centered-computing/nextdesign/blob/main/package-lock.json).

## Modules below the Java 25 LTS default

Verified Java **21** in the selected Harran source: [NextID](NextID/TECHNOLOGY-VERSIONS.md), [NextVoice](NextVoice/TECHNOLOGY-VERSIONS.md), [NextOrg](NextOrg/TECHNOLOGY-VERSIONS.md), [NextProject](NextProject/TECHNOLOGY-VERSIONS.md), [NextResult](NextResult/TECHNOLOGY-VERSIONS.md), [NextAI](NextAI/TECHNOLOGY-VERSIONS.md), [NextDeveloper](NextDeveloper/TECHNOLOGY-VERSIONS.md), [NextContribution](NextContribution/TECHNOLOGY-VERSIONS.md). [NextHuman](NextHuman/TECHNOLOGY-VERSIONS.md) also targets **21** in its NextCode snapshot; reconcile the standalone source before rollout. [NextLog](NextLog/TECHNOLOGY-VERSIONS.md) already targets **25** in source; the running image still needs verification. Java is not required for non-Java modules.

See the [per-module Technology Versions index](TECHNOLOGY-VERSIONS.md).

## Applying and maintaining these standards

- Track **used**, **selected target**, and **latest upstream** separately in NextDeveloper. Recheck the upstream source when planning a change. Do not let a new release silently change a default.
- NextLife-wide Java 25 adoption is the first implementation task. Inventory all modules; third-party or non-Java components keep their supported technology and must pass integration checks. Plan Angular, Maven and PostgreSQL changes explicitly and verify compatibility before rollout.
- Pin exact dependencies, toolchain versions and tested container digests. Verify build, tests, isolated Docker and integration paths. For a PostgreSQL major migration, verify extension compatibility, backup, restore/rehearsal and rollback before changing a real database; do not repoint an existing data volume at a different major image without a migration.
- Document justified exceptions, owning team and review conditions. Update this versioned file with evidence and approval when a standard changes. Keep the observed deployment version separate from the stated default.

## Open-source component versions

Each module's [Technology Versions file](TECHNOLOGY-VERSIONS.md) also lists significant open-source components: pinned version/revision, latest verified upstream release and source, license, [NextOpenSource Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core) reference where applicable, and upgrade assessment. Do not confuse upstream latest, reviewed Core snapshot and the module's deployed image. For unverified selections, check locks, manifests and runtime provenance instead of guessing. Keep full dependency inventories in the source product's lockfiles/SBOM and record exceptions before switching pins.

## Continuous standards and maintenance

Expose the reviewed coding conventions and selected technology standards to every assigned human Developer and Developer AI. Version the rules and link applicable module-specific exceptions. Compare module pins and observed runtime evidence on a recurring basis against the **approved target** and the vendor's support status; report verified gaps rather than assuming every new upstream release is mandatory. An older or unsupported component creates or updates one scoped maintenance work item for that module/technology/target, with evidence, owner, risks and acceptance criteria. Keep exceptions and review dates visible. Do not trigger unattended dependency upgrades, merges, deployment or duplicate work items. Update the module version record once the change is verified.

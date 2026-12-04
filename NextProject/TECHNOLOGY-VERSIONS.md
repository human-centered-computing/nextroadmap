# Technology Versions — NextProject

## Current installed local evidence — 2026-12-04

Spring Boot 4.2.0 / Java 25.0.5.1. See [installed components](../NextLife-Framework/INSTALLED-COMPONENTS.json) and [synchronization evidence](../NextLife-Framework/SYNCHRONIZATION-2026-12-04.md). Source migrations are merged and installed on the authorized local computer. Independent acceptance is separate.

## Historical baseline and earlier candidate observations

The dated source observations below preserve the pre-upgrade baseline and earlier migration attempts; they do not describe the current deployment.

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextproject/blob/c2d1bd042175e9dc1edcd9ecfbbeffbd1b3c9a80/backend/pom.xml) |
| Spring Boot | 3.5.16 | Validate a supported version with Java 25 | Not assessed for this module | [Build POM](https://github.com/human-centered-computing/nextproject/blob/c2d1bd042175e9dc1edcd9ecfbbeffbd1b3c9a80/backend/pom.xml) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

## Open-source components

Track significant open-source components here using pinned project evidence, official upstream releases, applicable license and a Core link when registered. This table does not replace a dependency lockfile or SBOM.

| Component | Pinned or observed version | Latest verified upstream | License | Source or Core registration | Upgrade assessment |
| --- | --- | --- | --- | --- | --- |
| Spring Boot | 3.5.16 | [4.2.0](https://github.com/spring-projects/spring-boot/releases/tag/v4.2.0) | Apache-2.0 | [Module build evidence](../NextLife-Framework/TECHNOLOGY-INVENTORY.md) | Assess compatible supported line with Java 25; latest upstream major is not an approved target |


## Local migration candidate — 2026-12-04

[Review branch](https://github.com/human-centered-computing/nextproject/pull/3), exact candidate `49cea0da3abf58a3d955c13a7654a01aee5705b1` based on `4b12cb3f1890508c54e7c332fb9a93671cd09940`. Java 25.0.5.1 LTS / Maven 3.10.2 Docker build and existing tests passed; final image returned health UP. Spring 3.5.16 is the tested bridge, not latest upstream 4.2.0. See the [upgrade roadmap](../NextLife-Framework/TECHNOLOGY-UPGRADE-PLAN.md) for actual local evidence and remaining exceptions.

The observed table above retains the earlier institutional source selection. This candidate is not merged/deployed provenance. PostgreSQL 18.7 fresh-database startup was checked where applicable; no existing database was migrated. Independent acceptance remains pending.

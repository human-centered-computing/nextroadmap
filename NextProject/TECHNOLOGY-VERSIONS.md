# Technology Versions — NextProject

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

# Technology Versions — NextAI

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextai/blob/5e7b1a8c8d3a2b2c8ac399d75968e725ebc42bcf/backend/pom.xml) |
| Spring Boot | 3.5.16 | Validate a supported version with Java 25 | Not assessed for this module | [Build POM](https://github.com/human-centered-computing/nextai/blob/5e7b1a8c8d3a2b2c8ac399d75968e725ebc42bcf/backend/pom.xml) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

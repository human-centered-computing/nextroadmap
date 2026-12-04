# Technology Versions — NextProject

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextproject/blob/c2d1bd042175e9dc1edcd9ecfbbeffbd1b3c9a80/backend/pom.xml) |
| Spring Boot | 3.5.16 | Validate a supported version with Java 25 | Not assessed for this module | [Build POM](https://github.com/human-centered-computing/nextproject/blob/c2d1bd042175e9dc1edcd9ecfbbeffbd1b3c9a80/backend/pom.xml) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

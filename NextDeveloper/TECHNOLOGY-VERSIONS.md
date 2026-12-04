# Technology Versions — NextDeveloper

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextdeveloper/blob/e93a62d3332f58852a1f8bfc2277993b475e0519/pom.xml) |
| Spring Boot | 3.4.5 | Validate a supported version with Java 25 | Not assessed for this module | [Build POM](https://github.com/human-centered-computing/nextdeveloper/blob/e93a62d3332f58852a1f8bfc2277993b475e0519/pom.xml) |
| Maven | 3.9.9 | 3.10.2, after verification | 3.10.2 | [Build image](https://github.com/human-centered-computing/nextdeveloper/blob/e93a62d3332f58852a1f8bfc2277993b475e0519/Dockerfile) |
| PostgreSQL | 17 (pilot image major) | Proposed 18.7 | 19.0 | [Pilot Compose](https://github.com/human-centered-computing/nextdeveloper/blob/main/compose.yaml) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

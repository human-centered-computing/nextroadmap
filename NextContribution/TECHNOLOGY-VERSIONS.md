# Technology Versions — NextContribution

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextcontribution/blob/72b6d89ea56ff4abee44cdebdfd72bfabb0f5917/pom.xml) |
| Spring Boot | 3.4.5 | Validate a supported version with Java 25 | Not assessed for this module | [Build POM](https://github.com/human-centered-computing/nextcontribution/blob/72b6d89ea56ff4abee44cdebdfd72bfabb0f5917/pom.xml) |
| Maven | 3.9.9 | 3.10.2, after verification | 3.10.2 | [Build image](https://github.com/human-centered-computing/nextcontribution/blob/72b6d89ea56ff4abee44cdebdfd72bfabb0f5917/Dockerfile) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

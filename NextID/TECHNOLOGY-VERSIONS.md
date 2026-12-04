# Technology Versions — NextID

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextid/blob/1ed3618e771a33ce0909c5afdd2de516e9205b18/identity/nextid/Dockerfile.core) |
| Keycloak | 26.8.2 | Verify Java 25 support in the pinned Core/product build before changing it | 26.8.2 at the check date | [Core lock](https://github.com/human-centered-computing/nextid/blob/1ed3618e771a33ce0909c5afdd2de516e9205b18/core.lock); [official downloads](https://www.keycloak.org/downloads) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

# Technology Versions — NextID

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 | 25 LTS | 27 latest major; 25 latest LTS | [Pinned build settings](https://github.com/human-centered-computing/nextid/blob/1ed3618e771a33ce0909c5afdd2de516e9205b18/identity/nextid/Dockerfile.core) |
| Keycloak | 26.8.2 | Verify Java 25 support in the pinned Core/product build before changing it | 26.8.2 at the check date | [Core lock](https://github.com/human-centered-computing/nextid/blob/1ed3618e771a33ce0909c5afdd2de516e9205b18/core.lock); [official downloads](https://www.keycloak.org/downloads) |

## Upgrade assessment

Below the Java 25 LTS standard. Review compatibility and verify build, tests, Docker and rollback before changing the approved pin.

## Open-source components

Track significant open-source components here using pinned project evidence, official upstream releases, applicable license and a Core link when registered. This table does not replace a dependency lockfile or SBOM.

| Component | Pinned or observed version | Latest verified upstream | License | Source or Core registration | Upgrade assessment |
| --- | --- | --- | --- | --- | --- |
| Keycloak | 26.8.2 | [26.8.2](https://www.keycloak.org/downloads) | Apache-2.0 | [NextID-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextID-Core) | Verify the pinned Core and listener on Java 25; do not update blindly |


## Outstanding migration boundary — 2026-12-04

See the [explicit exception and exit criteria](../NextLife-Framework/TECHNOLOGY-UPGRADE-PLAN.md#explicit-outstanding-exceptions). No source upgrade or runtime verification is claimed for this module in the local Java 25 batch.

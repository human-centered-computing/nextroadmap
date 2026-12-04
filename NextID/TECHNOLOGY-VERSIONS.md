# Technology Versions — NextID

## Current installed local evidence — 2026-12-04

Keycloak 26.8.2 / Java 25.0.5.1. See [installed components](../NextLife-Framework/INSTALLED-COMPONENTS.json) and [synchronization evidence](../NextLife-Framework/SYNCHRONIZATION-2026-12-04.md). Source migrations are merged and installed on the authorized local computer. Independent acceptance is separate.

## Historical baseline and earlier candidate observations

The dated source observations below preserve the pre-upgrade baseline and earlier migration attempts; they do not describe the current deployment.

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

## Follow-through: verified Java 25 candidate

Subsequent source verification resolved the initial uncertainty: official Keycloak 26.8.2 commit `e514445f9dcdabc5bdcf67cab56c1e49655de067` has exactly the locked Core tree `6f439a9bda71c39bf725150cea5d50f149e423f6`. [NextID PR #5](https://github.com/human-centered-computing/nextid/pull/5), candidate `fe352a18ee1cae27987fc60392be97315eeeecb4`, builds Core and product on Java 25/Maven 3.10.2 and runs on Temurin 25.0.5.1 LTS.

Core's 53-module source build and product listener/optimized build passed; vendor tests were skipped by the existing build command. Fresh PostgreSQL 18.7 readiness, discovery/JWKS, synthetic login, login HTML, unauthorized-admin denial, refresh and logout-refresh rejection passed. Listener bytecode remains 17 for vendor SPI compatibility; runtime is 25. Existing PostgreSQL 16 storage is unchanged. Full upstream/browser/theme/audit/recovery checks and independent acceptance remain open. The earlier eight-product batch exclusion is superseded for this local build/runtime candidate only.

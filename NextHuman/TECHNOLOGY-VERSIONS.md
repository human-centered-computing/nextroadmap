# Technology Versions — NextHuman

## Current installed local evidence — 2026-12-04

Spring Boot 4.2.0 / Java 25.0.5.1. See [installed components](../NextLife-Framework/INSTALLED-COMPONENTS.json) and [synchronization evidence](../NextLife-Framework/SYNCHRONIZATION-2026-12-04.md). Source migrations are merged and installed on the authorized local computer. Independent acceptance is separate.

## Historical baseline and earlier candidate observations

The dated source observations below preserve the pre-upgrade baseline and earlier migration attempts; they do not describe the current deployment.

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Java | 21 in NextCode snapshot | 25 LTS once canonical source is verified | 27 latest major; 25 latest LTS | [Snapshot POM](https://github.com/human-centered-computing/nextcode/blob/225a5f4b7d583eed268b1c835321629b33076485/NextHuman/pom.xml) |

## Upgrade assessment

The selected standalone ref was not resolved during the inventory. Reconcile the canonical revision and running image before changing pins.

## Open-source components

Track significant open-source components here using pinned project evidence, official upstream releases, applicable license and a Core link when registered. This table does not replace a dependency lockfile or SBOM.

| Component | Pinned or observed version | Latest verified upstream | License | Source or Core registration | Upgrade assessment |
| --- | --- | --- | --- | --- | --- |
| Spring Boot | 3.4.5 (NextCode snapshot; standalone pin not verified) | [4.2.0](https://github.com/spring-projects/spring-boot/releases/tag/v4.2.0) | Apache-2.0 | [Module build evidence](../NextLife-Framework/TECHNOLOGY-INVENTORY.md) | Assess compatible supported line with Java 25; latest upstream major is not an approved target |


## Outstanding migration boundary — 2026-12-04

See the [explicit exception and exit criteria](../NextLife-Framework/TECHNOLOGY-UPGRADE-PLAN.md#explicit-outstanding-exceptions). No source upgrade or runtime verification is claimed for this module in the local Java 25 batch.

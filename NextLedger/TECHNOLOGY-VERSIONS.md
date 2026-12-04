# Technology Versions — NextLedger

## Current installed local evidence — 2026-12-04

Go 1.27 build / CometBFT 0.40.0. See [installed components](../NextLife-Framework/INSTALLED-COMPONENTS.json) and [synchronization evidence](../NextLife-Framework/SYNCHRONIZATION-2026-12-04.md). Source migrations are merged and installed on the authorized local computer. Independent acceptance is separate.

## Historical baseline and earlier candidate observations

The dated source observations below preserve the pre-upgrade baseline and earlier migration attempts; they do not describe the current deployment.

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Application technology | Not verified | Apply the relevant platform standard once an implementation is confirmed | Not assessed | Inspect the module lockfiles, CI, container sources and deployed provenance |

## Upgrade assessment

No independently verified application technology version was established for this module in the sampled source. This does not rule out inherited or unpublished runtime dependencies.

## Open-source components

Track significant open-source components here using pinned project evidence, official upstream releases, applicable license and a Core link when registered. This table does not replace a dependency lockfile or SBOM.

| Component | Pinned or observed version | Latest verified upstream | License | Source or Core registration | Upgrade assessment |
| --- | --- | --- | --- | --- | --- |
| CometBFT | v0.40.0 | [v0.40.0, upstream latest label at check](https://github.com/cometbft/cometbft/releases/tag/v0.40.0) | Apache-2.0 | [NextLedger-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core) | Preserve the exact [core.lock](https://github.com/human-centered-computing/nextledger/blob/808da19af93d66320c60814eef7e5b997653d3f8/core.lock) commit; assess compatibility before changing it |

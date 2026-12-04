# Technology Versions — NextDesign

## Current installed local evidence — 2026-12-04

Angular 22.3.2 / Node 26.14.0 build / TypeScript 6.0.3. See [installed components](../NextLife-Framework/INSTALLED-COMPONENTS.json) and [synchronization evidence](../NextLife-Framework/SYNCHRONIZATION-2026-12-04.md). Source migrations are merged and installed on the authorized local computer. Independent acceptance is separate.

## Historical baseline and earlier candidate observations

The dated source observations below preserve the pre-upgrade baseline and earlier migration attempts; they do not describe the current deployment.

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Angular core | 21.2.17 (CLI 21.2.15) | 22.3.2 | 22.3.2 | [Frontend lock](https://github.com/human-centered-computing/nextdesign/blob/d4a25dece1f674f8a3fff6279d118e3fcb7b6703/package-lock.json); [official release](https://github.com/angular/angular/releases/tag/v22.3.2) |
| Node.js build image | 22-alpine | Set when checking Angular 22 compatibility | Not independently assessed in this file | [Dockerfile](https://github.com/human-centered-computing/nextdesign/blob/d4a25dece1f674f8a3fff6279d118e3fcb7b6703/Dockerfile) |

## Upgrade assessment

Verify the running frontend digest. Test the shared Angular migration before release; this is not evidence of a live upgrade.

## Open-source components

Track significant open-source components here using pinned project evidence, official upstream releases, applicable license and a Core link when registered. This table does not replace a dependency lockfile or SBOM.

| Component | Pinned or observed version | Latest verified upstream | License | Source or Core registration | Upgrade assessment |
| --- | --- | --- | --- | --- | --- |
| Angular Material and CDK | 21.2.14 | [22.3.2](https://github.com/angular/components/releases/tag/v22.3.2) | MIT | [NextDesign lockfile](https://github.com/human-centered-computing/nextdesign/blob/d4a25dece1f674f8a3fff6279d118e3fcb7b6703/package-lock.json) | Validate with Angular 22 as one migration |


## Local migration candidate — 2026-12-04

[NextDesign PR #7](https://github.com/human-centered-computing/nextdesign/pull/7) implements Angular/Material/CDK 22.3.2, CLI/build 22.3.0, TypeScript 6.0.3, exact direct npm dependencies, Node 26.14.0 LTS and Nginx 1.30.8 runtime images by immutable digest. Linux Docker checks passed: 102 Angular tests, 10 native tests, production build and central/native image smoke. Npm audit reported zero known vulnerabilities after compatible fixes. Native macOS embedded Sass crashed; host-native tests are not claimed to pass.

The table above preserves the earlier source selection; this is not an institutional deployment update. See the [upgrade roadmap](../NextLife-Framework/TECHNOLOGY-UPGRADE-PLAN.md) for exact source revision, exceptions and pending independent/browser acceptance.

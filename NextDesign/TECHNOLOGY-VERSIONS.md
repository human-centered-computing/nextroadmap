# Technology Versions — NextDesign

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

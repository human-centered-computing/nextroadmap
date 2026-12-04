# Technology Versions — NextCode

## Current installed local evidence — 2026-12-04

forgejo version 17.0.2+gitea-1.22.0 (release name 17.0.2) built with GNU Make 4.4.1, go1.26.11 : bindata, timetzdata, sqlite, sqlite_unlock_notify. See [installed components](../NextLife-Framework/INSTALLED-COMPONENTS.json) and [synchronization evidence](../NextLife-Framework/SYNCHRONIZATION-2026-12-04.md). Source migrations are merged and installed on the authorized local computer. Independent acceptance is separate.

## Historical baseline and earlier candidate observations

The dated source observations below preserve the pre-upgrade baseline and earlier migration attempts; they do not describe the current deployment.

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Forgejo | 17.0.2 rootless, digest-pinned | Keep the verified current version for the sync pilot | 17.0.2 at the check date | [Compose](https://github.com/human-centered-computing/nextcode/blob/225a5f4b7d583eed268b1c835321629b33076485/compose.yaml); [Forgejo releases](https://forgejo.org/releases/) |

## Upgrade assessment

Java applications mirrored inside NextCode are different from the Forgejo host runtime; track their versions separately.

## Open-source components

Track significant open-source components here using pinned project evidence, official upstream releases, applicable license and a Core link when registered. This table does not replace a dependency lockfile or SBOM.

| Component | Pinned or observed version | Latest verified upstream | License | Source or Core registration | Upgrade assessment |
| --- | --- | --- | --- | --- | --- |
| Forgejo | 17.0.2, rootless digest-pinned | [17.0.2](https://forgejo.org/releases/) | GPL-3.0-or-later | [NextCode-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextCode-Core) | Keep the verified pin for the sync pilot |

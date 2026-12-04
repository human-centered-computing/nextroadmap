# Technology Versions — NextCode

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

# Technology Versions — NextSupport

Assessment: 2026-12-04. Values below are repository evidence unless stated otherwise. Platform defaults: [Software Standards](../SOFTWARE-STANDARDS.md).

| Technology | Observed project version | Selected target | Latest verified upstream | Evidence |
| --- | --- | --- | --- | --- |
| Python build/runtime image | 3.13-alpine | Keep current pin pending compatibility review | Not independently assessed | [Pinned Dockerfile](https://github.com/human-centered-computing/nextsupport/blob/fcae48ad27a57e9da013bec40dfd1de91eaf182d/service/Dockerfile) |

## Upgrade assessment

No Java build found at the sampled pin. Verify integration with the upgraded Java modules; do not rewrite this service for the Java migration.

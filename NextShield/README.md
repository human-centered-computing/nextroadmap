# NextShield
[Architecture analysis](ANALYSIS.md)

NextShield is the NextLife **local reversible personal-data shielding module**, with both a browser workflow and a trusted API for NextAI.

- UI: detect → mask → manually review → safely copy → restore external response.
- API: tokenize entire outbound context; keep original values and restore capability within private infrastructure; restore locally after generation.
- Source reference: [pii-shield](https://github.com/human-centered-computing/pii-shield).
- NextAI must maintain the current CONFIDENTIAL local-only and RESTRICTED deny policies. Masks are not proof of anonymity.
- Status: [standalone private repository](https://github.com/human-centered-computing/nextshield) created; text encode/decode API and operator UI implemented, 8 local tests passing. NextAI integration remains in a [draft PR](https://github.com/human-centered-computing/nextai/pull/4); NextID integration and production review pending.

- API: `POST /api/v1/encode` and `POST /api/v1/decode`; legacy mask/restore aliases retained.

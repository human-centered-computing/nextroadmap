# Local GitHub and Docker synchronization — 2026-12-04

The human requested full GitHub/local synchronization, current compatible components, backups, and updates to both this repository and the NextLife NextRoadmap page. This record describes the local computer deployment at https://nextlife.harran.edu.tr/nextroadmap, not a separate remote production server.

## Installed evidence

[INSTALLED-COMPONENTS.json](./INSTALLED-COMPONENTS.json) is the same sanitized manifest served by `/assets/deployment-versions.json` and displayed in the NextRoadmap runtime table. It contains the verification timestamp, installed versions, compatibility targets and immutable source/image identities. [INSTALLED-JAVA-RUNTIMES.json](./INSTALLED-JAVA-RUNTIMES.json) verifies Spring Boot 4.2.0 embedded in the nine running Java application archives and Java 25.0.5.1 in those containers.

The shared UI is GitHub NextDesign main `fbe9068cb3256344111249ffc170524d6280e487`, built from a clean source checkout and deployed to NextLife, NextRole, NextLog, NextSupport, NextVoice, NextDeveloper, NextContribution, NextLedger and the standalone preview. NextNotify is enabled in the shared catalog. Menu descriptions support hover, keyboard focus and Escape, with translations. NextCode retains its repositories/settings while consuming the shared theme.

## Changes and validation

- Angular/Material/CDK 22.3.2, CLI/build 22.3.0, Node 26.14.0 LTS and TypeScript 6.0.3: 112 Angular tests, 10 native UI tests, production bundle and container deployment passed.
- Nine Spring applications: Spring Boot 4.2.0 / Spring 7 / Jackson 3, Java 25.0.5.1 LTS, Maven 3.10.2. Existing tests passed: NextVoice 41, NextOrg 19, NextProject 5, NextResult 6, NextAI 23, NextDeveloper 66, NextHuman 4, NextContribution 12, NextLog 5 (181 total). JSON coercion, stream constraints and date compatibility remain explicitly configured. NextHuman's four tests include its 24-case synthetic benchmark.
- NextID: Keycloak 26.8.2 with Java 25.0.5.1. Seven isolated synthetic checks passed: discovery, JWKS, login, login HTML, anonymous admin denial, refresh and logout revocation. The full upstream Keycloak vendor suite was not run.
- NextNotify: Node 26, seven tests. NextSupport: Python 3.15.2, three tests. NextRole: Python 3.15.2, eleven tests. Institutional configuration/release/backup/theme tests: twenty passed.
- NextLedger: Go 1.27 toolchain, unchanged CometBFT 0.40 protocol; tests/vet and image build passed. Four nodes rolled in sequence, verified identical state directories; observed heights advanced 130256 → 130263.
- Forgejo 17.0.2 retained as current stable. NGINX stable 1.30.8, Ollama 0.40.21 and pinned llama.cpp server v1.1.1. New llama.cpp passed model health and synthetic inference with the existing read-only GGUF. Ollama API/version and copied model inventory passed in isolation; the existing Ollama model inventory is empty, so no Ollama model inference is claimed.

## Explicit compatibility exceptions

TypeScript 7.0.2 is newer upstream but outside Angular 22's `>=6.0 <6.1` range; retain 6.0.3 until Angular supports 7 and the shared UI regression suite passes. Owner role: NextDesign maintainer.

PostgreSQL 19.0 is newer upstream. Existing active databases retain supported major versions 16 and 17, patched to 16.16 and 17.12 using the same data volumes. A future major migration needs a representative restore/extension rehearsal and acceptance. Owner role: database/NextDevOps maintainer. Legacy rollback containers are preserved; they are not advertised as updated active application databases.

Resolved Spring transitive libraries follow the tested Boot 4.2 BOM; arbitrary individually newest transitive/OS packages are not claimed. This is not a complete vulnerability audit or independent architecture/security acceptance.

## Recovery and data preservation

Before changes, all 22 root repositories received verified full Git bundles and source archives. An encrypted database snapshot covered fourteen PostgreSQL containers / twenty-eight databases and a Forgejo SQLite integrity check; every PostgreSQL backup was restored into isolated test containers. Encryption roundtrip passed. A fresh consistent encrypted NextNotify SQLite backup also passed integrity and decryption checks. Recovery keys, secrets, database contents and local private paths are excluded from this repository.

No database volume was deleted and no Git history was force-pushed. Previous local branches, source archives and old Docker images remain available for rollback. The module status collector and independent acceptance are separate future work; the runtime table does not assign completion percentages or claim that all roadmap work is complete.

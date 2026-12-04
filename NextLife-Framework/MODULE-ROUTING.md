# NLF-A03 — canonical module routing and local delivery status

- Decision date: 2026-12-01 (Europe/Istanbul).
- Status: Authorized routing decision; specifically tested local implementation Verified; independent review / main merges pending. Supplements NLF-A01 / NLF-A02 without replacing domain ownership or historical counts.
- Authorization: requesting human explicitly required every module entry to use the NextLife origin plus module name, authorized local Docker operation and GitHub publication, and requested this roadmap reconciliation. No production/server rollout or new user privilege grant follows.
- Accountability: requesting HCC human maintainer; institutional operational owner and independent reviewer to be assigned. AI-assisted record; self-run tests are not independent acceptance.

## Decision and boundaries

Canonical module entries are `https://nextlife.harran.edu.tr/{lowercaseModuleId}`: `/nextid`, `/nextrole`, `/nextlog`, `/nextsupport`, `/nextvoice`, `/nextorg`, and the same pattern for prepared modules. The portal's own home is `/home`. The current institution deployment catalog has 32 module entry routes plus the portal home; this deployment-specific count does not replace the broader Framework repository/product inventory.

NextLife owns the shared shell, route, user context, logo/home behavior and permission-aware health-driven navigation. Backends remain independent Docker services, domain APIs and databases. One origin does not combine their data ownership or grant a universal session permission. NextID authenticates people/workloads; NextRole/NextID supply permissions; every product enforces its own scope and operation rights. NextOrg owns institutions/units; NextConfig owns reviewed non-secret institutional seed/deployment settings; NextVoice owns original feedback and personal tracking.

NextConfig holds `entryUrl` for every configured module and a shared routing policy. Preparation rejects noncanonical entry/menu URLs; the registry advertises only configured healthy modules; the frontend normalizes accepted entries to the portal origin/module ID. Prepared routes may show a preparation screen and must not be represented as implemented/active services. Module entry links (`links`) are separate from explicitly invoked operational/native endpoints (`serviceLinks`).

NextRole/NextLog/NextSupport old browser roots redirect with HTTP 308 to the corresponding portal path and retain query parameters. Existing APIs, static assets and `/auth/callback` remain compatible with in-flight logins/API consumers. NextID root points to `/nextid`; its `/realms` issuer, discovery, signing-key, native account/admin endpoints remain at their existing identity-service address to avoid invalidating signed issuer contracts. The in-shell NextID page provides the current identity and explicit account/advanced administration links; it is not an embedded replacement for the native identity console.

## Observed implementation and source evidence

| Domain | Tested local state | Authoritative evidence |
|---|---|---|
| Shared portal/routes | NextOrg management, NextVoice submission/tracking, NextRole/NextLog/NextSupport pages, in-shell NextID identity entry and prepared routes | [NextLife 034e8a8](https://github.com/human-centered-computing/nextlife/tree/034e8a899a979941335f9f2966edbc1d9ed6459d), [PR #4](https://github.com/human-centered-computing/nextlife/pull/4) |
| Institution directory | PostgreSQL institution/unit API, scoped permissions and local Docker deployment | [NextOrg 1e55c43](https://github.com/human-centered-computing/nextorg/tree/1e55c433b0ac7b9521877f9cd9f49321b5d79e5c), [NORG-A01](../NextOrg/ANALYSIS.md) |
| Routing, seed and independent deployment | Canonical policy, institution Docker layers, legacy redirects and pinned sources | [NextConfig f29c7c7](https://github.com/human-centered-computing/nextconfig/tree/f29c7c7402e2f36340e05845ea8bb7309949877b), [routing contract](https://github.com/human-centered-computing/nextconfig/blob/f29c7c7402e2f36340e05845ea8bb7309949877b/harran.edu.tr/deployment/ROUTING.md), [PR #6](https://github.com/human-centered-computing/nextconfig/pull/6) |
| Feedback | Initial authenticated submission and own tracking only | [NextVoice ff6be14](https://github.com/human-centered-computing/nextvoice/tree/ff6be1486d9a7f85ba4fea453386e00536f78c38), [NV-A01](../NextVoice/ANALYSIS.md) |

## Executed acceptance and limits

- 38 shared frontend automated tests and production build passed. The count covers the shared application, not each individual module.
- Nginx configuration was checked before deployment. Local HTTPS checks passed for all configured entry pages, canonical menu URLs, query-preserving legacy redirects, anonymous API denial and the preserved NextID issuer. Certificates and hostnames remained validated.
- Real NextID Authorization Code + PKCE/MFA and SSO reuse passed through the canonical portal with protected NextRole, NextLog and NextSupport reads. The synthetic NextVoice submission/own-tracking check and NextOrg scoped CRUD check also passed through the same-origin portal.
- Evidence is reproducible with [routing check](https://github.com/human-centered-computing/nextconfig/blob/f29c7c7402e2f36340e05845ea8bb7309949877b/scripts/check-module-routing.py), [SSO check](https://github.com/human-centered-computing/nextconfig/blob/f29c7c7402e2f36340e05845ea8bb7309949877b/scripts/check-domain-deployment.py), and module-specific synthetic checks. Private runtime reports/tokens/real records are not copied into NextRoadmap.
- Tests used the authorized local Docker installation. This is not public internet hosting, independent security acceptance, a manual browser/accessibility audit, complete backup/restore validation or demonstrated human benefit. Development PRs are drafts, not new main merges. Production release, rollback evidence and accountable ownership remain review gates.

## Revised next sequence

1. Complete NextVoice positive feedback and optional NextOrg target selection with the central institutional default and least-privilege target lookup, as specified in NV-A01. Do not invent satisfaction scores.
2. Independently review the submitted product/configuration PRs, authorization scope, usability/localization, privacy, multi-institution negatives, seed/manual-edit persistence and restore/rollback. No automatic privilege grants or self-approval.
3. Implement reasoned feedback responses and justified NextTask links, then separately authorized transformation-project candidates through NextProject and actual outcome evaluation through NextResult. The three assessed tracks do not require three actions for every submission.
4. Keep organizational membership/person records, automated grants, all other module implementations, the NextDeveloper factory and production rollout outside the completed pilot claim. Measure user effort, misrouting, access failures and accessibility against an agreed baseline before claiming benefit.

## Later 2026-12-01 catalog expansion

The all-module NextRole request expands the institution catalog from the earlier 32 prepared module entries to 44 module entries plus the portal home, covering the 36 Framework products and nine related workspaces already identified in NLF-A02. Their canonical paths follow the same policy; activation/health checks remain separate. [NROLE-A02](../NextRole/ANALYSIS.md) and [source/test evidence](../NextRole/DELIVERY-EVIDENCE.md) record the 45-module / 229-permission catalog, implementation boundaries and local verification. Preserve the earlier snapshot as dated evidence, not a conflicting current count.

## Portal follow-up analysis

See [NextLife portal ownership and cross-module navigation](PORTAL-AND-NAVIGATION.md). This follow-up does not change the earlier routing decision or mark any new route active.

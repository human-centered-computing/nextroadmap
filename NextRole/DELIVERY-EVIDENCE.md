# NextRole delivery evidence — NROLE-A02

Date: 2026-12-01, Europe/Istanbul. Self-run local technical evidence; independent acceptance pending. Scope is the authorized all-module role catalog, not implementation of every module. Original analysis and decisions remain in [ANALYSIS.md](ANALYSIS.md). AI-assisted implementation and retrospective reconciliation disclosed; no claim that this record preceded the code.

## Pinned evidence sources

- [NextRole 2ca4b37](https://github.com/human-centered-computing/nextrole/tree/2ca4b37fadd47e5b41504aff32a1fb1090ff4519), [product PR #2](https://github.com/human-centered-computing/nextrole/pull/2).
- [NextLife UI 21c9f7f](https://github.com/human-centered-computing/nextlife/tree/21c9f7f8314d1cb539ce64af500b44c640f40da9), [UI PR #4](https://github.com/human-centered-computing/nextlife/pull/4).
- [NextConfig 1ed87f4](https://github.com/human-centered-computing/nextconfig/tree/1ed87f41848d52ac81c09d3d1d84ae57d71fc58c), [institution catalog](https://github.com/human-centered-computing/nextconfig/blob/1ed87f41848d52ac81c09d3d1d84ae57d71fc58c/harran.edu.tr/NextRole/authorization-catalog.json), [configuration PR #6](https://github.com/human-centered-computing/nextconfig/pull/6).
- Catalog source: pinned 36-product Framework main snapshot recorded in the catalog plus the nine related workspaces from NLF-A02. This expands the deployment's earlier 32 prepared module-entry snapshot to 44 module routes plus the portal home; it does not retroactively change that earlier observation.

## Requirement / implementation / evidence matrix

| Requirement | Code / data owner | Executed evidence | State |
|---|---|---|---|
| NR-01: every agreed module is discoverable for role administration, even without a web client | NextConfig authorization catalog; NextRole `load_catalog`, `application_catalog` | `test_all_declared_modules_appear_without_oidc_web_clients`; live coverage of all 45 modules / 229 definitions | Verified locally |
| NR-02: canonical module grouping preserves raw assignment identities | NextRole `application_for_role`, `_role_model`, `assignment_model` | Prefix/longest-ID and raw-client regression tests; live role-to-module checks | Verified locally |
| NR-03: wrong-module assignment rejected | NextRole `assignment_role` | `test_assign_rejects_a_role_selected_under_another_module`; UI selected-module filtering | Verified locally |
| NR-04: same role name in two clients cannot revoke the wrong client role | NextRole `revoke_assignment` | `test_client_role_revoke_uses_matching_client_and_role_id` | Verified synthetically |
| NR-05: a portal role does not imply every product's rights | NextRole access map and UI role filtering | Server negative test plus UI `keeps portal roles out of another module assignment list` | Verified for tested mapping; runtime still enforced per product |
| NR-06: planned definitions are not reported as implemented/active services | NextConfig metadata; NextRole API whitelist; NextLife role labels | Planned-module status and public-role metadata regressions; live NextLedger planned / NextOrg implemented labels | Verified locally |
| NR-07: assignment and revocation remain distinct; high-risk delete/scope not low-risk | NextRole authorization / risk model | Dedicated negative method/role tests and delete/global risk test | Verified for tested cases; independent approval workflow not implemented |
| NR-08: role definition registration does not grant users access | NextID bootstrap and institutional first-run definition list | Existing initial-user/service-client assignment configuration compared unchanged; initialization preserves existing users | Configuration/observed local initialization; no global grant policy inferred |
| NR-09: real protected same-origin operation | NextLife HTTPS proxy, NextID, NextRole | `check-nextrole-catalog.py`: PKCE/MFA/SSO, declared role coverage, synthetic assign, view map, revoke and cleanup | Verified locally |
| NR-10: all-module UI remains buildable and prevents stale role selection | NextLife NextRole workspace | Shared frontend suite 41 passes and production build; three module-scoping tests | Verified locally |

Service suite: 11 tests in [test_catalog.py](https://github.com/human-centered-computing/nextrole/blob/2ca4b37fadd47e5b41504aff32a1fb1090ff4519/service/test_catalog.py). The shared frontend count is not 41 NextRole-specific tests. Live check: [check-nextrole-catalog.py](https://github.com/human-centered-computing/nextconfig/blob/1ed87f41848d52ac81c09d3d1d84ae57d71fc58c/scripts/check-nextrole-catalog.py). Runtime reports and actual identity/permission records remain private and are not copied here.

## Environment and unresolved evidence

The API and shared UI were built from GitHub-pinned sources and activated on the authorized local Docker installation. Canonical `/nextrole` and protected APIs use the existing NextID issuer, certificate validation and institutional configuration. NextRole was healthy; declared definitions were present. A credential-less temporary synthetic user received one test role and had it revoked, then was removed. Existing credentials and unrelated assignments were preserved. Prepared modules are not advertised as running applications just because their role definitions exist.

This evidence does not establish independent assurance, public production availability, all-product runtime enforcement, inherited/composite-role completeness, delegation/expiry, an enforced approval workflow, manual accessibility/usability audit, full recovery/rollback or measured human benefit. Independent reviewer/operational owner assignment remains open. No main merge has been performed for this delivery.

## Next stage

Consult this record and NROLE-A02 before further changes. Reconcile actual per-product enforcement with each declared permission, expose gaps clearly, and review explicit scope/inheritance and approval/expiry contracts before implementing them. Improve both the analysis and code from observed results; retain dated history and exact evidence links. Declare a user-effort/access-error baseline and observation window before claiming benefit.

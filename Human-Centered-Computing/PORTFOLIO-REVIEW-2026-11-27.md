# Human-Centered Computing — portfolio status and gap report

[English](PORTFOLIO-REVIEW-2026-11-27.md) · [Türkçe](PORTFOLIO-REVIEW-2026-11-27.tr.md)

**Assessment date:** 27 November 2026 · **Status:** analysis and planning; proposed priorities subject to human approval. This is a portfolio report, not a replacement for individual project analyses.

## Executive assessment

The ecosystem has moved from conceptual architecture to a defined software production model and its first tested reusable product foundation. The most important gap is **operational integration and demonstrable human benefit**, not a shortage of named modules.

Verified inventory: **18 organization repositories** (7 public, 11 private), **31 NextLife module/workspace directories**, **46 project-specific analysis records plus one analysis template** on the assessed NextRoadmap main branch. This follow-up proposes the separate 47th project analysis for NextConfig. Repository or document counts do not establish functional completeness.

## Portfolio maturity

| Area | Observed state | Outstanding work |
|---|---|---|
| [HCC governance](https://github.com/human-centered-computing/.github) | Policies, engineering and contribution standards, AI governance, bilingual README convention | Owners and responsible reviewers; enforceable review gates; license/visibility rationale; operational compliance evidence |
| [NextRoadmap](https://github.com/human-centered-computing/nextroadmap) | Private canonical project analysis and separate project folders | Keep every plan current; record decisions, versions, alternatives, dependencies and acceptance criteria; no operational application yet |
| [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) | Twelve human/AI/hybrid roles; advisory repository guard has passing runs; local Git templates and contracts | Running orchestrator, task states, specialist handoffs, restricted workers, durable evidence and independent approval |
| [Architecture](https://github.com/human-centered-computing/nextarchitecture), [Design](https://github.com/human-centered-computing/nextdesign), [Security](https://github.com/human-centered-computing/nextsecurity), [DevOps](https://github.com/human-centered-computing/nextdevops), [Human-Centered Transformation Architect](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect) | Independent private workspaces and templates | Per-project ADRs, UI/accessibility artifacts, test/security evidence, release/rollback records and human-centered baselines |
| [NextOpenSource](https://github.com/human-centered-computing/nextopensource) | Public shared Core; original NextID-Core source snapshot pinned and verified | Additional components must undergo provenance, license, maintenance, dependency, security and upgrade assessment; no indiscriminate copying |
| [NextID](https://github.com/human-centered-computing/nextid) | Public product, bilingual UI/resources and README, PostgreSQL/Docker build; latest PR build/synthetic realm smoke test passed; PR #1 merged | Main image workflow ongoing at report time. Confirm registry image/tag/digest, package visibility, full localization, security, accessibility, backup/restore and identity lifecycle |
| [NextConfig](https://github.com/human-centered-computing/nextconfig) | Private, institution-domain/module hierarchy; Harran NextLife, NextID and NextRole folders and READMEs | Actual reviewed configuration schema, secret injection, isolation, dry run, approval, rollback and environment management; no real institution setup |
| [NextLife framework](https://github.com/human-centered-computing/nextlife-framework) | 31 module/workspace directories; primarily specifications | NextRole, NextApproval, identity/organization/person and durable workflow contracts; most services and integrations not implemented in HCC |
| [Review Council](https://github.com/human-centered-computing/human-centered-review-council) / [NextCouncil](https://github.com/human-centered-computing/nextcouncil) | Governance charter, review procedures and case-management specification | Real independent human appointments and delegated authority, consent, conflicts, appeal, evidence and operating service |
| [Tapetum Framework](https://github.com/human-centered-computing/tapetum-framework) | Research source, experimental protocols and results | Reproduce experiments, review limitations and validate actual user impact independently |
| [Tapetum Sentinel](https://github.com/human-centered-computing/tapetum-sentinel) | Architecture scaffold; API and placeholder service/tests | Working video pipeline, data provenance, model evaluation, offline operation, privacy and verified use case |
| [PII-Shield](https://github.com/human-centered-computing/pii-shield) | README/license; conceptual architecture | Working detection/masking pipeline, accuracy, leakage and failure tests |
| [Human-Centered Universe](https://github.com/human-centered-computing/human-centered-universe) | Narrative, translation and web/experiment assets | Verify interactive experience, accessibility, reproducibility and evidence boundaries |

## Prioritized plan

These are proposed priorities, not deadlines or authority to deploy.

| Priority | Work package | Primary workspaces | Exit evidence |
|---|---|---|---|
| P0.1 | Finish first product distribution | NextID, NextDevOps, NextSecurity | Published image pulls by its verified digest; healthy synthetic realm; sign-in/logout, token expiry, revocation, theme/language tests; reviewed license and dependency/security checks |
| P0.2 | Identity, roles and institutional configuration | NextRole, NextID, NextConfig, NextArchitecture | Approved role/group policy, separate identities and institution boundaries, deny-by-default, tenant isolation, no self-grants, revocation and configuration rollback |
| P0.3 | Demonstrate one complete software-factory cycle on a bounded synthetic task | NextDeveloper, NextRoadmap, NextArchitecture, NextDesign, NextOpenSource, NextSecurity, NextDevOps | Stable task ID and revision; input/output per role; scoped permissions; test evidence; human approval; release/rollback record. No role approves its own work |
| P0.4 | Establish human-impact and independent contribution review | Next Human-Centered Transformation Architect, NextResult, NextContribution, NextAudit, Review Council | Baseline, measured outcome and adverse effects, uncertainty, independently reviewed contribution evidence, reasoned human decision; real reviewer appointments |
| P1 | Shared execution foundations | NextTask, NextFlow, NextIntegration, NextLog, NextMonitor, NextStorage, NextApproval | Versioned API/event contracts; durable workflow/recovery; privacy-aware logs; backups and restore drills; no redundant authority |
| P2 | Expand only after pilot evidence | Remaining NextLife modules and separate research projects | Per-project reuse/native decision, human-need justification, reviewed source/license, practical acceptance and independent outcome evidence |

## First acceptance pilot and measurement

Use synthetic accounts and an isolated environment, not live organizational identity. Record time to complete sign-in, task completion and error rate; accessibility and language coverage; correct denied/expired/revoked access; configuration time and rollback/recovery. Record actual values, method, test conditions, uncertainty and harms. Establish baseline and target with human reviewers before the pilot. A successful Docker build, repository count or commit count is not proof of benefit.

## Immediate decisions needed

1. Responsible human owners and independent reviewers for the pilot and release.
2. Approved NextID original-product license, security acceptance, image visibility and release version.
3. NextID–NextRole model and NextConfig secret/tenant isolation contract.
4. Approved synthetic factory task and outcome criteria; no real institutional deployment until separately authorized.

## Evidence and tracking

- [NextID PR #1](https://github.com/human-centered-computing/nextid/pull/1) — merged after successful [candidate check](https://github.com/human-centered-computing/nextid/actions/runs/45969099667).
- [Main build/publication run](https://github.com/human-centered-computing/nextid/actions/runs/45969852612) — in progress at assessment time; no image publication or production readiness claimed.
- [NextConfig](https://github.com/human-centered-computing/nextconfig) · [NextConfig analysis](../NextConfig/ANALYSIS.md) · [NextLife foundation analysis](../NextLife-Framework/ANALYSIS.md).
- [Canonical portfolio analysis](ANALYSIS.md) · [NextID analysis](../NextID/ANALYSIS.md) · [NextRole analysis](../NextRole/ANALYSIS.md) · [NextDeveloper analysis](../NextDeveloper/ANALYSIS.md) · [NextResult analysis](../NextResult/ANALYSIS.md) · [NextContribution analysis](../NextContribution/ANALYSIS.md) · [NextAudit analysis](../NextAudit/ANALYSIS.md).

Institution-specific secrets and personal data are not part of this report. NextRoadmap remains private; implementation, publication of sensitive information and live deployment require their own authorization.

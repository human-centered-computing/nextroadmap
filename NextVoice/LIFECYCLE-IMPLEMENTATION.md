# NextVoice lifecycle integration — executed local pilot

Date: 2026-12-01, Europe/Istanbul. The human explicitly requested implementation of NV-A02, then selected **suggestions and human approval first; model connection later**. This record supersedes analysis-only current-status statements for the delivered pilot, while preserving the original plan and broader acceptance backlog. [Turkish requirements](LIFECYCLE-AND-BENEFIT.tr.md) · [English requirements](LIFECYCLE-AND-BENEFIT.md).

## Delivered behavior

- Center can respond directly or use the existing scoped representative support path. New user-visible resolution now creates a closure request; the beneficiary confirms or requests review. Existing RESOLVED cases retain their historical state without fabricated requests, consent or scores.
- Only the verified registered human owner can answer. Confirmation and optional usefulness are separate: integer 1–10, DECLINED or NOT_APPLICABLE. Review requires a reason, restores RECEIVED/ASSIGNED as appropriate and preserves prior requests. Replies are revision/idempotency protected. Representatives receive closure state only, never the owner's rating/comment.
- Center can create a DRAFT transformation candidate in independent NextProject or link another verified source case to an existing candidate. Requires Center project plus target operation/view permissions and institution scope. NextProject verifies the source with NextVoice using the scoped actor; it stores source IDs/revisions/reason, not internal unit notes. Candidate creation is not approval, budget authorization or project launch.
- Invitation and answer are transactionally recorded in a persistent NextVoice outbox. A dedicated `nextvoice-result-writer` client has only `nextresult.ingest`, target audience and institution scope. It has no identity-admin rights. NextResult requires that producer identity as well as its role; a human with the role cannot proxy ingestion. Only acknowledged matching event IDs are marked delivered.
- Independent NextResult persists idempotent receipts and merges invitation/answer into one assessment. Its protected dashboard shows invitation/answer/rated counts, coverage, distribution and nonrating states. Evidence is explicitly SELF_REPORTED_USEFULNESS, never independently verified benefit. Raw identity, owner comments and internal notes are not transferred. Multiple project links do not duplicate the underlying assessment.
- Independent NextAI supplies a bounded ASSIST-only API and shared UI. Explicit provider approval/model configuration is required before any outbound content. Deployed provider is unconfigured/disabled by the user's selection. Generated drafts, when a provider is later approved, require explicit human selection into an editable response; the gateway has no tools or application-action credentials. No real inference, model download or autonomous operation occurred.

## Source and deployment evidence

| Product | Pinned source | Executed checks |
|---|---|---|
| nextvoice | `d507aae271af723f6bf85ccf3ddd1d6d3e2897de` | 36 service/migration tests (34 API + 2 migration), host and Java 21 Docker |
| nextlife | `43759689954bc0eab4799036f3ee1c4ac3ae5c85` | 65 UI tests, production build and shared portal Docker build |
| nextproject | `6d1f51a3d00169583624a68fa1cc1a9c8d9c67d6` | 4 service/security tests, Java 21 Docker |
| nextresult | `a01ee458465137cbdc1d4e7e053dfaac74e91e3b` | 4 service/security tests, Java 21 Docker |
| nextai | `53f6ba52ce8fc470efec3a6d902f4b15e2cd3f08` | 3 service/security/provider-isolation tests, Java 21 Docker; synthetic provider only |

The last NextVoice commit only exposes the optional NextResult variables in independent compose.yaml; backend content matches the tested privacy/closure revision. All product source is fetched from fixed HCC GitHub revisions through NextConfig. Existing source/realm/credentials/MFA and database volumes were preserved. A private backup preceded forward migration V7. New NextProject/NextResult V1 schemas use separate PostgreSQL volumes; NextAI is stateless.

Canonical shared routes: `/nextvoice`, `/nextvoicecenter`, `/nextvoiceresponse`, `/nextproject`, `/nextresult`, `/nextai` on https://nextlife.harran.edu.tr . New APIs are independently deployed and loopback-bound at ports 8201/8203/8205; common NextID issuer and logo/menu remain. NextConfig owns role definitions, public-client audiences, routing/provider policy, Docker commands and generated private secrets. Permanent administrator policy includes the new declared operations. NextRole verified 45 domain modules and 237 permissions; Center/Response remain workspaces.

## Real HTTPS acceptance

`nextconfig/scripts/check-nextvoice-lifecycle.py` passed actual NextID PKCE/MFA/SSO, create/replay candidate, existing-project linkage, unverified-source rejection, owner-only closure, invalid/fractional score rejection, confirmation, decline/review, and persistent outcome transfer. It deliberately stopped the local NextResult API: the source accepted and durably retained the owner's statement, then delivery resumed after receiver restart. Actual producer restriction and the unconfigured ASSIST/no-actions policy passed. No real provider received data.

`check-nextvoice-response.py` passed the representative privacy/reassignment/revocation/support path with the new pending closure projection. `check-module-routing.py` passed shared routes, legacy redirects, protected endpoints and unchanged issuer. All five new/relevant entries, including NextResult after its polling recovery interval, appeared in active menu metadata. `check-administrator-headers.py` retained full-administrator access to the institution and 402 directory/routing entries. `check-nextrole-catalog.py` passed 237-role coverage and disposable assignment/revocation cleanup.

Temporary actors/cases/projects/memberships, outbox and receiver receipts/assessments were cleaned only by generated fixture owner/marker/IDs after their outbox drained. No production representatives, users' statements or empirical outcomes were exported. TLS verification remained enabled. UI checks were automated; this is not a full manual accessibility or independent production audit.

## Findings corrected during verification

1. Live servlet error dispatch initially masked expected 503/400 as 403 in the three new services. Reusing bounded ProblemDetail handling preserved the real status without weakening security. The complete HTTPS flow then passed.
2. Testing immediately after restart encountered an API/DNS readiness race. The reproducible lifecycle check now waits for canonical protected endpoints before authentication; actual failure assertions remain strict.
3. Docker storage became constrained by old build cache. Only reproducible cache older than two hours was pruned (12.75 GB); no volumes/database data were removed.
4. Registry health polling briefly removes an intentionally stopped receiver, then restores it. Recovery was verified rather than treating its transient absence as a permanent menu defect.

## Explicit pilot boundaries and next stages

- NextProject pilot owns draft candidates/source links, not the full NP-01/NP-02 execution/approval/budget lifecycle. Project linking is synchronous, source-verified and retry-safe in this pilot, rather than the planned asynchronous project outbox: a failed call retains the UI draft and does not display a successful link. NextResult transfer, where losing owner evidence would be unacceptable, is durable/outbox-based now.
- The original closure decision remains immutable with replay protection; a new remedy after rejection creates a new request. [Owner completion](COMPLETION.md) now adds separately versioned usefulness correction/withdrawal and renewed review. Exceptional administrative closure, retention/deletion propagation and invitation expiration remain further workflows. Unanswered invitations stay INVITED, not a fabricated score or automatic approval. No email/SMS/push notification integration is claimed.
- NextResult provides source evidence and transparent pilot summaries, not a validated causal human-benefit algorithm, population representativeness or independent benefit findings. Baseline/follow-up/harms and broader independent evaluation remain the NR-01 program.
- NextAI model selection is expressly deferred. Source-grounded retrieval/classification, bounded delegated execution, institution-specific ethical escalation and independent automation evaluation remain later NV-AUTO01 gates. The present mode cannot send a response, approve/launch a project, close a case or manufacture a user's score.
- Local Docker deployment is verified. Public production release, independent review and new main merges remain pending. Drafts: [NextProject #1](https://github.com/human-centered-computing/nextproject/pull/1), [NextResult #1](https://github.com/human-centered-computing/nextresult/pull/1), [NextAI #1](https://github.com/human-centered-computing/nextai/pull/1), plus existing NextVoice/NextLife/NextConfig/NextRoadmap drafts.

Institution deployment/source/role/provider configuration and reproducible acceptance scripts: NextConfig `84f48c19770af8617f474e835753cc44e71da2be`. GitHub draft reviews are updated to this delivered scope; no main merge was performed.

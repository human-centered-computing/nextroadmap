# NextLedger — upstream-driven implementation roadmap

[English](COMETBFT-ROADMAP.md) · [Türkçe](COMETBFT-ROADMAP.tr.md) · [Analysis](ANALYSIS.md)

**Plan ID NLEDGER-R01 · 2026-11-30 · Proposed plan.** Founder approved the upstream-first planning direction, with four initial institutional candidates and independent operation. No institution has joined; no pilot has been built or tested; implementation/release requires the applicable scoped authorization and review.

## 1. Verified upstream baseline

[NextLedger-Core import proposal](https://github.com/human-centered-computing/nextopensource/pull/5) pins CometBFT v0.40.0 / `0880b4d378f347ab16e54ec677ff50d803f37d62`, Apache-2.0. The revision was inspected in a clean local clone; source inspection is not a build, security audit or runtime test.

| Reuse as supplied by CometBFT | Exact upstream evidence |
|---|---|
| Equal-power testnet generation, shared genesis and separate keys | [testnet.go](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/cmd/cometbft/commands/testnet.go) — `cometbft testnet --v 4 --o ./testnet` |
| Network peers and persistent peer configuration | [configuration](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/configuration.md), [config template](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/config/toml.go) |
| Proposer rotation, signed voting, quorum and block finality | [proposer selection](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/consensus/proposer-selection.md), [consensus](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/consensus/consensus.md) |
| Ledger storage, block sync, recovery and optional application-compatible snapshot state sync | [production](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/running-in-production.md), [block sync](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/block-sync.md), [state sync](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/state-sync.md) |
| Application interface and transaction transport | [ABCI methods](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/abci/abci++_methods.md), [ABCI app requirements](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/abci/abci++_app_requirements.md), [sample app](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/abci/example/kvstore/kvstore.go), [RPC routes](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/rpc/core/routes.go) |

No custom blockchain, leader token, consensus, P2P network or validator signature system. Upstream source stays unmodified unless separately reviewed; use ABCI++ to implement application rules. Upstream RPC is internal, not a public source-data API.

## 2. Responsibilities to implement in NextLedger

- **Application registry:** deterministic ledger state for authorized application ID, approved schema/version, permitted commitment policy, signer public-key reference and status; only minimal non-sensitive metadata. Start with contribution and policy-approved log fixtures.
- **Evidence transaction:** caller event/idempotency ID, authorized application ID, source signature, source event time when approved, versioned commitment to permitted canonical content (with fresh secret nonce held by the source), algorithm/schema version. Source database ID and raw data remain off-chain. Authenticate and authorize via NextID/NextRole at submission plus deterministic signature/policy validation in the replicated application.
- **Final ledger identity:** allocate ordered transaction ID in deterministic block execution, not separately from each institution's local database sequence. Bind application ID, transaction ID, approved commit-time semantics and input commitment into a final versioned receipt. Distinguish source-declared time from consensus block time; do not promise a regulated timestamp. Never require a caller to sign an ID not yet assigned; source signing and final inclusion proof are distinct.
- **ABCI++ adapter:** `CheckTx` provides preflight only; `PrepareProposal`/`ProcessProposal` set and validate admissible proposals; `FinalizeBlock` deterministically executes authorized actions and generates results/index events; `Commit` persists application state. Equivalent inputs must yield identical state and app hash. No external APIs, local wall clock, random values generated independently during replicated execution, or shared mutable central SQL state in consensus. Use the upstream sample only as a structural example, not a production authorization model.
- **API and durable outbox:** `registerApplication`, `submitEvidence`, `getReceipt`, `verifyReceipt`, `supersede` logical operations (to be specified in an OpenAPI contract). Use local durable pending-event storage, scoped auth, idempotent retry and independent endpoints. CometBFT mempool provides no durable delivery guarantee. Submission success is not finality; verify committed execution result, receipt inclusion and trusted header/validator commit evidence before final status. Separate pending, committed-valid, invalid/conflict and unavailable.
- **Security and privacy:** keys independently created/custodied, immutable evidence revisions rather than raw source records, no credentials or identifying voter records on-chain, independent checkpoints, recovery and human-authorized membership changes. NextConfig private endpoints/key references; NextAudit verifies independently; NextSecurity tests and reviews; NextMonitor observes quorum, lag, queue, proposer change and recovery; NextResult measures human benefit.

## 3. Implementation sequence

| Phase | Work / owner | Measurable exit condition (proposed) |
|---|---|---|
| P0 · Source readiness | NextOpenSource and NextSecurity review pinned Core, license/NOTICE, dependency/SBOM, supported version and reproducible build recipe | Exact commit/tree and artifact digest recorded; review findings resolved or explicitly accepted; reviewable PR |
| P1 · Four neutral test nodes | NextLedger/NextDevOps use stock testnet generation, four independent test homes, one vote each, same genesis, unique ephemeral keys, persistent peers and distinct APIs; use synthetic sample app only | Four validators see same committed height/hash; no central node dependency; repeatable setup and teardown |
| P2 · NextLedger application | NextLedger builds deterministic ABCI service with registry, evidence, receipt/linked revision and state persistence; provider-neutral contract | Identical app hashes across four nodes, repeatable commitment, unauthorized/replayed/conflicting event tests, ordered unique transaction IDs, source tamper detected |
| P3 · API & recovery | NextID/NextRole integration, per-node authorized API, durable pending queue and receipt reconciliation; separate source/committed timestamps | Independent clients can submit to any healthy API; no lost pending events on process restart; no false final receipts; retries deduplicate |
| P4 · Failure and security | NextArchitecture, NextSecurity, NextAudit test each node outage/proposer handoff, two-offline degraded operation, partitions, reconnection, state/block sync, credential revocation and backups | Three of four finalize; with two online, durable pending and existing-proof verification only, no conflicting commits; after quorum returns, all nodes converge and pending IDs resolve once. All six institution pairs tested. Predeclare delay and recovery targets |
| P5 · Institutional pilot readiness | NextApproval, NextConfig, NextDevOps, affected-person and institutional owners review membership, independent operation, retention, jurisdiction and support | Each of four proposed participants separately authorizes roles/network/data, validates key custody and monitoring; NextSecurity/NextAudit acceptance and human-benefit evaluation before deployment |

The candidate institutions are Harran University (coordination, not mandatory leader), Hacettepe University, Şanlıurfa Metropolitan Municipality, and **Almanya Üniversitesi** (provisional label). Neutral test slots precede real participation.

## 4. Operational limits and escalation

With four equal validators the threshold is three. An offline proposer can be replaced by the stock consensus mechanism. Any one institution outage must allow progress when the other three are healthy and connected. Two online institutions can serve available previously committed evidence and durably accept pending events, but do **not** finalize new canonical blocks until quorum returns. Reconnect via block sync or verified supported state sync, then resume voting according to eligibility; preserve signing state and never double-sign. Two-of-four automatic quorum reduction is out of scope. Seven independent equal validators with five votes remains an option if uninterrupted new finality during any two institutional outages is later mandatory.

Compare the pilot with a signed append-only log alternative. Record verification time, disputed-record resolution time, privacy risks, operational effort, and understandable correction/appeal outcomes before accepting increased complexity. The ledger proves integrity of committed evidence, not the truth, legality or benefit of the source record. No deployment or test result is claimed.

## 5. Implementation progress and local test decision — 2026-11-30

The founder authorized preparing the synthetic four-node setup, then requested that remaining fault/recovery validation be performed **locally**, not through automatically triggered GitHub tests. Preserve all earlier planning and acceptance criteria.

| Work | Status and evidence |
|---|---|
| Core registration | **Completed:** [NextOpenSource/Core/NextLedger-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core), merged [PR #5](https://github.com/human-centered-computing/nextopensource/pull/5), pinned v0.40.0. Full dependency/security acceptance remains pending. |
| Product pilot setup | **Merged; local acceptance pending:** [NextLedger PR #2](https://github.com/human-centered-computing/nextledger/pull/2); Docker Compose, four separate validator homes, synthetic keys, equal weights, source lock and smoke harness are prepared. Four-language READMEs aligned; old Fabric design preserved as history. Merge commit: `f1d296616f30105be75a9e8f1b6d866e6d29f77b`. |
| Private institutional configuration | **Prepared for review:** [NextConfig PR #3](https://github.com/human-centered-computing/nextconfig/pull/3); disabled Harran template, four candidates including Almanya Üniversitesi; no real endpoints or keys. |
| Framework documentation | **Prepared for review:** [NextLife Framework PR #12](https://github.com/human-centered-computing/nextlife-framework/pull/12); four-language module definition aligned. |
| Observed CI results | [Run 1](https://github.com/human-centered-computing/nextledger/actions/runs/46426265014): source build passed, test init permission failed and was fixed. [Run 2](https://github.com/human-centered-computing/nextledger/actions/runs/46426720666): source build, four unique validators/keys, same genesis, equal votes and container startup passed; logs show nodes finalizing common blocks. Smoke test could not reach published RPC on internal-only Docker network. A dedicated bridge with loopback-only published RPC and improved diagnostics was committed; runtime after correction is **not verified**. No automated PR workflow remains; manual option retained. |
| Next step | **Local test pending:** use the [testnet instructions](https://github.com/human-centered-computing/nextledger/tree/main/deploy/testnet) on an authorized Docker host. Run `bash lab.sh init`, `bash lab.sh up`, `bash lab.sh test`, `bash lab.sh status`, `bash lab.sh stop`. Validate single outages, six paired outages, recovery/convergence and fixture submission. Record exact revision, results and unresolved findings before accepting P1. |

The pilot is synthetic with the upstream demonstration app, not a production ledger. P2 (custom ABCI application registry/evidence IDs, commitments, receipt semantics), P3 (API, authorization, durable queue), independent security tests and real institution authorization remain outstanding.

## 6. Approved P2 work plan — 2026-11-30

**Decision:** Begin developing the P2 application core; P1 local fault and recovery acceptance remains open. Starting P2 does not imply P1 acceptance or real institutional participation. Keep CometBFT v0.40.0 unmodified. Product code belongs in NextLedger; planning and acceptance evidence in NextRoadmap.

| Order | Work package | Delivery and verification |
|---|---|---|
| P2.1 | Application registry | Administrator-signed registration, unique increasing Application ID, application public key; synthetic contribution and log examples. Reject unauthorized registration and duplicate names. |
| P2.2 | Evidence and signatures | Version, chain ID, opaque event ID, Application ID, SHA-256 content commitment with secret nonce, and Ed25519-signed deterministic encoding. Raw source data/IDs and nonce remain off-chain. Test tampering, wrong application, signature and cross-chain replay. |
| P2.3 | Final transaction and receipt | Bind increasing Transaction ID, block height, common UTC block time, application ID, commitment and receipt hash in block order. Exact signed event retries return the original receipt; conflicting events are rejected. Corrections append linked records, preserving history. |
| P2.4 | ABCI++ and state storage | CheckTx, PrepareProposal, ProcessProposal, FinalizeBlock, Commit and query adapter; identical inputs yield identical app hashes. Each node has independently persisted committed state and restores it on restart. |
| P2.5 | Local acceptance | Unit and deterministic replay tests, invalid signatures/IDs/conflicts/revisions, restart; then identical IDs, receipts and app hashes across four nodes. Single and paired outages and recovery are validated locally under P1/P4. |
| P2.6 | Review and next phase | Record implementation, test commands, exact version and observed results in PR. Proceed after acceptance to P3 API, NextID/NextRole, durable pending queue and independent NextAudit verification. |

**Limits:** P2 is an application core, not a production API or independent secure inclusion proof. The application receipt does not replace CometBFT validator signatures. Two online validators cannot finalize new blocks; durable pending intake belongs to P3. No real institutional connections or keys. No automatically triggered GitHub tests; record local test results. **Status: P2 approved and development started; acceptance tests not yet completed.**

### P2 implementation progress — 2026-11-30

[NextLedger PR #3](https://github.com/human-centered-computing/nextledger/pull/3) was merged into main (`c9b737ff1b5ec71f00147d39012cf136a5336d94`) after the P1 PR #2 merge. The initial version includes the application registry, Ed25519 signatures, sequential IDs, SHA-256 content commitments, linked revisions, receipts, ABCI++ adapter and atomic local state storage. Using Go 1.25.0, dependency hash verification, three named tests (deterministic ledger, commitments, two independent ABCI instances and restart), `go vet ./...` and server build passed. No automatic GitHub test was triggered. Fresh synthetic four-node ABCI integration, local fault and sync acceptance, and independent security review remain **pending**. P2 acceptance and P3 API are not complete.

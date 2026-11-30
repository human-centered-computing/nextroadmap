# NextLedger — blockchain and record integrity analysis

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

> **Current direction (NLEDGER-D02, 2026-11-30):** See the four-independent-institution proposal below. It supersedes the earlier two-organization topology and Fabric-first candidate for the next synthetic pilot; the earlier analysis remains below as decision history. Production selection and institutional participation remain unapproved.

- Analysis ID: NLEDGER-A01 — 2026-11-30.
- Decision: Founder approved creation of an independent NextLedger module for record integrity and the recommended direction of a permissioned blockchain. Preferred pilot candidate: Hyperledger Fabric. Production technology/version, administrators, legal data policy, keys and deployment are not authorized by this foundation.
- Accountable human: HCC maintainer; source and institutional owners, independently managed validator domains, affected-person representatives and reviewers to be identified.
- Evidence: [NextLedger](https://github.com/human-centered-computing/nextledger) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextLedger) · [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance) · [NextContribution analysis](../NextContribution/ANALYSIS.md) · [NextAudit analysis](../NextAudit/ANALYSIS.md) · [NLF-A02](../NextLife-Framework/MODULE-RESPONSIBILITIES.md) · [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final) · [Fabric endorsement](https://hyperledger-fabric.readthedocs.io/en/latest/endorsement-policies.html).
- Attribution: founder's direction; AI-assisted architecture/analysis. Repository and documentation foundation only, no runtime or evidence of real-world integrity.

## Human Need & Scope

Protect institutional records, contributions, approvals, collected data and publicly reported outcomes against silent alteration or suppression, support understandable correction/appeal and increase confidence without creating permanent sensitive dossiers or automatic decisions. Integrity guarantees do not establish initial truth, lawful authority, fair outcomes or actual human benefit. Select eligible evidence based on purpose, data classification, legal retention and independent review; do not anchor every system log or raw ballot by default.

## Alternatives & Proposed Architecture

Compare (A) access controls, append-only audit and protected backups; (B) signed append-only transparency log with Merkle batching and independently witnessed checkpoints; (C) permissioned multi-organization Fabric network. A/B are needed baselines and possible simpler first stage; (C) is the preferred pilot direction when independent trust domains justify the added operational cost. Do not invent a blockchain protocol, token or cryptocurrency. Compare pinned upstream releases, precise licenses/edition, capacity, maintenance, security, recovery, infrastructure cost, accessibility and privacy; NextArchitecture and NextOpenSource prepare an ADR for human review.

Source module commits exact authorized revision and outbox; NextLedger constructs versioned randomized commitment/signature, minimal metadata and receipt; approved evidence only goes on-chain. Keep full records and salts/mappings off-chain under scoped access; avoid predictable plain hashes and person-linked metadata. Correction adds linked revision (off-chain lawful deletion remains possible). Independent nodes and verifier-held checkpoints protect history against tampering/truncation according to documented fault assumptions. Separate endorsement policy from ordering consensus; initial logical members are Harran University and HCC; no actual operational participation is claimed. NextAudit independently verifies, NextSecurity tests, NextApproval records required human authorization and NextConfig holds private settings and key references. NextVote anchors approved aggregate or unlinkable election evidence only; never voter-linked raw ballots.

## Pilot, Acceptance & Human Benefit

Use synthetic data and ephemeral keys only, following [architecture](https://github.com/human-centered-computing/nextledger/blob/main/docs/ARCHITECTURE.md) and [pilot plan](https://github.com/human-centered-computing/nextledger/blob/main/docs/SYNTHETIC-PILOT.md). Predeclare evidence selection, integrity and availability metrics, threat assumptions, baseline effort, required run count, latency/operating cost ceiling, recovery policy and independent reviewers. Compare simple independent log against Fabric sandbox. Test modification, missing/truncated history, replay, correction, partial commits, key lifecycle, isolation, privacy and vote secrecy. Acknowledge that even a distributed chain fails independent trust when all administrative domains collude or are compromised. Verify human benefit separately (e.g., less time investigating disputed revisions and understood correction rights), not count transactions or assume blockchain itself delivers benefit.

This analysis establishes the product and pilot direction only. Implement/test in NextLedger on a scoped authorized task, review evidence and real data/production decisions independently. No operational chain is claimed.

## Initial Consortium & Expansion

Founder decision: start with Harran University and Human-Centered Computing as the two logical organizations, with future authorized institutions admitted through versioned membership governance. The [network topology](https://github.com/human-centered-computing/nextledger/blob/main/docs/NETWORK-TOPOLOGY.md) proposes four SmartBFT orderers (two per organization), one peer per member in the synthetic lab, separate MSPs/credential control, and both members' endorsement. Four orderers require three for quorum and tolerate one faulty orderer under the assumptions; this does not tolerate an entire founding institution's failure or compromise. Future organizations join with explicitly approved roles, channel-history disclosure review, MSP admission, configuration-policy approvals and verified synchronization. Target four independently operated ordering domains for one whole-domain fault tolerance, subject to actual independent control. NextApproval records membership/governance decisions, NextAudit and NextSecurity verify controls, NextConfig references private settings. No actual institutional commitment, keys, deployment, or real data are authorized or claimed.

## NLEDGER-D02 — Four independent institutional validators (proposal, 2026-11-30)

Founder direction: prepare an organization-neutral four-validator test architecture, with the following **candidate** institutions for subsequent selection and explicit approval.

| Slot | Proposed institution | Intended role |
|---|---|---|
| Validator 1 | Harran University (Harran Üniversitesi) | Pilot coordination / proposed center; one independent validator vote |
| Validator 2 | Hacettepe University (Hacettepe Üniversitesi) | One independent validator vote |
| Validator 3 | Şanlıurfa Metropolitan Municipality (Şanlıurfa Büyükşehir Belediyesi) | One independent validator vote |
| Validator 4 | Almanya Üniversitesi (German university; provisional label) | One independent validator vote |

Harran's proposed coordination role does not give it unilateral control of consensus, other institutions' private keys, or privileged access to source records. All four validator slots have equal voting weight. The names are proposals only, not confirmed partnerships, assigned infrastructure, or commitments.

### Proposed technical direction

- Register CometBFT as the preferred candidate for this synthetic pilot, using the [NextLedger-Core import proposal](https://github.com/human-centered-computing/nextopensource/pull/5) (v0.40.0, pinned upstream). Preserve Fabric as an earlier evaluated alternative; final adoption follows architecture, licensing, security, maintenance and cost review.
- Each independently administered validator uses its own private key and public validator identity. A shared reviewed genesis configuration lists public keys and voting weights, while authenticated P2P distributes block proposals and signed votes. The NextLedger application exposes consistent evidence-submission and verification APIs; do not hand-roll consensus or transfer private keys.
- More than two-thirds voting power is required: three of four equal-weight validators. With three healthy independent honest validators, the pilot targets progress despite one faulty or offline validator under protocol assumptions; two unavailable validators must halt finalization. Do not bypass the quorum. Four processes on one administrator's host demonstrate protocol behavior only.
- First prepare four neutral test slots, use synthetic evidence and ephemeral keys, and parameterize the eventual institutional endpoints in private NextConfig. A single-node bootstrap can demonstrate local semantics but cannot establish independent trust. Connecting any real institution requires its separately confirmed consent, governance, operational/security and data-sharing review.
- Application registration assigns an application ID; the ledger assigns a globally ordered transaction ID and approved timestamp; content commitment covers a deterministic versioned encoding of the IDs, timestamp and permitted content using a fresh secret nonce retained off-chain. Do not publish raw source IDs or personal data. The original data remains with its source owner; technical validation is not proof of its truth or human benefit.
- Acceptance: verify signatures and commitment integrity, deterministic app processing, rejection of replay or conflicting IDs, three-of-four finality, delay/partition and one-validator outage, safe halt with two outages, recovery and ledger convergence, and privacy. Define timing, cost and independent audit criteria before running the pilot.

References: [CometBFT consensus specification](https://github.com/cometbft/cometbft/blob/main/spec/consensus/consensus.md); [four-node fault tolerance and configuration](https://github.com/cometbft/cometbft/blob/main/docs/core/using-cometbft.md).

Status: **Proposed**. No real deployment, partnership, credentials, testing, legal or security acceptance is asserted. NextArchitecture, NextSecurity and NextApproval review before implementation/release; NextResult measures effects on people's time, rights and trust separately.

# NextShield — architecture and security analysis
- Decision date: 2026-12-05
- Status: standalone repository created; text MVP implemented and locally tested (8 tests); production rollout pending.
- Upstream reference: https://github.com/human-centered-computing/pii-shield
- Upstream live demo: https://human-centered-computing.github.io/pii-shield/
- Canonical source: https://github.com/human-centered-computing/nextshield (private, AGPL-3.0). Earlier framework staging is superseded.

## Purpose
NextShield provides human-accessible reversible PII masking and a local API boundary for NextAI. Personal identifiers are replaced by opaque per-session tokens before third-party model traffic. The original-token mapping never enters model prompts. On return, only the same authorized local session can restore original data.

## Current verified baseline
pii-shield **now includes** substantial Angular/TypeScript code, browser Web Worker, rule and optional NER detector, OCR/document extraction, token dictionary, manual editing and an AI query demonstration. The old 2026-11-27 PII-Shield analysis incorrectly said README/LICENSE only; retain it as historical evidence and supersede that specific status with this inventory.

NextAI implements a Spring Boot central gateway and classification restrictions: PUBLIC/INTERNAL allowed for approved targets, CONFIDENTIAL only LOCAL, RESTRICTED denied; legacy /assist and /voice/suggest are distinct paths. A hybrid fallback or subscription CLI bridge may be external. These boundaries must be covered in any integration test.

## Proposed flows
UI: authenticate with NextID/NextRole → paste/upload locally → detect and mask → highlight false negatives and allow manual fixes → copy/send only masked content → paste/receive reply → restore in trusted environment → review and delete mapping.
API: NextAI authorizes classification and provider → NextShield mask whole outbound content including metadata → approved external model receives masked prompt → NextShield restore result using private capability → deliver restored response to authorized original caller → delete mapping.

## Security position (non-negotiable)
- Detecting PII is probabilistic and rule-dependent: **no tool can guarantee that all personal information is found** in free-form prose, images or contextual inferences. Reversible pseudonymization is not anonymity.
- Local only for vault, session capability and original values. Per-session 256-bit random capability; 15-minute TTL, delete endpoint; encrypted persistent vault only if later required.
- **Fail closed** if shield, authorization, detector/inspection policy or mapping restore fails. Prevent raw prompt logging, analytics leakage, uncontrolled retries, exception printing and third-party observability.
- Preserve NextAI classification checks. Masking does not silently downgrade CONFIDENTIAL or RESTRICTED to PUBLIC.
- NextID/NextRole tenant isolation and least-privilege for UI; server-to-server secret isolation for NextAI; separate storage of keys, audits without original content.
- No unchecked failover to direct provider calls, even in Hybrid, CLI, /assist, workers and background tasks.
- Before cloud enablement, locally test broad multilingual/person/health/legal datasets and run a human-reviewed PII false-negative evaluation, network canary test, DPIA/KVKK assessment and independent security review.

## Implementation phases and acceptance
1. MVP: standalone FastAPI text API, short-lived token vault, web UI, Docker, unit tests; **prototype only**.
2. NextAI integration: central gateway hooks before every external adapter and after responses; failure = 503 with no provider call. Integrate legacy routes or block them; prove against mocked remote provider.
3. Production: upstream Angular PII-Shield richer browser detectors, OCR/UDF/PDF and human correction workflow; NextID/OIDC BFF, NextRole permissions, tenant partitioning, encrypted at-rest vault if persistence required, rate limiting and audited review.
4. Measured validation: synthetic multilingual benchmark, missed-identifier metrics, manual correction time, leak tests and human-centred outcome reporting to NextResult/NextAudit.

## API v1 outline
POST /api/v1/encode {text,manual_terms,session_id?,restore_key?} → {masked_text,session_id,restore_key,counts,review_required}.
POST /api/v1/decode {text,session_id,restore_key} → {text,restored_count,unresolved_tokens}.
DELETE /api/v1/sessions/{session_id}, header X-NextShield-Session-Key.
Bearer service authentication for trusted internal calls; NOT a finished NextID multiuser interface.

## Risks and unresolved tasks
Frontend integration under the common NextLife shell and translations EN (default)/TR/DE/AR remain to be completed. Local-NER and document parity with pii-shield are not yet implemented. Production rollout is not approved.

Legacy mask/restore routes remain aliases; use encode/decode in new clients. The UI calls these same endpoints and requires review acknowledgement before its copy action.

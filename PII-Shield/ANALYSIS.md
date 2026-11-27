# PII-Shield — portfolio analysis
- Plan ID: PII-A01
- Status: Proposed / analysis only, 2026-11-27.
- Evidence: [Repository](https://github.com/human-centered-computing/pii-shield).
- Decision owner: HCC human maintainer; accountable human and independent reviewer pending.

## What and why
Client-side sensitive information masking before AI data transfer.

## Verified baseline and gap
Repository contains README and LICENSE only, describing proposed browser architecture; no source implementation or test evidence.

## Reuse and original scope
- Candidates: Original Angular/TypeScript Web Worker design with candidate Transformers.js/ONNX Runtime, PDF.js/Mammoth and rules; compare maintained entity-recognition components, verify exact licenses, model/data terms and browser limitations.
- HCC-specific work: Implement local-only masking, human review/correction, output demasking and fail-closed opt-in AI egress; no credentials stored or raw text sent unintentionally.
- Dependencies: NextAI, NextAudit, NextResult.

## Future sequence and acceptance
1. Inventory versions, licenses, dependencies, risks, costs, alternatives, human need and current evidence.
2. Approve criteria, pilot scope and independent reviewer before implementation. Synthetic multilingual PII corpus; measure false negatives and positives, latency and human correction time, verify network egress under failures and malicious documents; do not claim complete privacy from masking.
3. Record measured outcomes, uncertainty, adverse effects, actual tests and corrections; no claim of benefit or readiness without evidence.

## Result and next step
Source/documentation analysis only; no implementation, release, rights change, deployment or spending authorized. Review and refine this project-specific analysis; maintain historical decisions.

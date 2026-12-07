# NextLawyer — proposed product requirements
**ID:** NLAW-REQ-v0.1 · **Status:** Candidate; validation/implementation not authorized.

| ID | Priority | Requirement | Synthetic acceptance |
| --- | --- | --- | --- |
| NLAW-R01 | P0 | Verify qualified user's identity, role, professional authority and matter access | Deny cross-office/cross-matter access even when document ID is known |
| NLAW-R02 | P0 | Conflict-check and scoped engagement review before client matter activation | Restricted check raises conflicts without exposing unrelated client's data |
| NLAW-R03 | P0 | Confidentiality, minimization, lawful-basis/transfer review, encryption, retention/hold and audit | No unauthorized file/prompt/export/log disclosures in threat tests |
| NLAW-R04 | P0 | Human lawyer approval for conclusions, deadlines, communications and any filing/signature | Block unsigned or unreviewed external action; distinguish suggestion from approved action |
| NLAW-R05 | P0 | Primary-law citation provenance (authority, identifier, jurisdiction, effective date, URL/archived text, reviewer) | Detect invented, invalid, expired and wrong-jurisdiction sources |
| NLAW-R06 | P1 | Evidence timeline with source pointers, contradictions and dispute labels | A reviewer can trace each factual assertion to evidence or an allegation |
| NLAW-R07 | P1 | Draft generation with explicit AI/author and revision history | Show edits, uncertainty, missing authority and stop when validation fails |
| NLAW-R08 | P1 | Accessible plain-language client explanation, including no-AI human channel | Compare correct understanding and exclusion across test participants |
| NLAW-R09 | P1 | Matter-specific legal source index and safe search | Never retrieve unrelated privileged matters or silently treat commentary as primary law |
| NLAW-R10 | P1 | Shared APIs only; standalone function when NextAI or peer service unavailable | Controlled degraded mode and no cascading module failure |
| NLAW-R11 | P1 | Privacy-safe status/reminders and audit events | Redacted notification and minimum metadata logged; rights checked on retrieval |
| NLAW-R12 | P2 | Consent-appropriate human outcome evaluation separated from service metrics | Baseline vs verified outcomes and harms; no individual risk scores |
| NLAW-R13 | P2 | Interoperable export/deletion/access correction under verified policy | Portable, attributable files without leaking another matter |
| NLAW-R14 | P2 | Versioned localization and authoritative legal-language handling | User language can change without changing legal source interpretation |

## Hard stop conditions
Missing authorization or verifiable source, uncertain deadline, conflict unresolved, prohibited data transmission, unreviewed generated authority, cross-matter exposure or legal/ethical contradiction: **hold action and escalate to the assigned lawyer**. Automatically generated outputs must remain draft-labelled until human approval.

## Pending constraints
Qualified legal and technical reviewer; jurisdiction-specific statutes/procedural codes; professional confidentiality model; law-library and case-management licensing; retention/deletion obligations; accessibility and hosting requirements; cost model; exact source revisions. These requirements are design proposals, not verified software.

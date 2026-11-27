# NextConfig — institutional configuration analysis

- Status: private documentation workspace created; proposed development and review, 2026-11-27.
- Evidence: [NextConfig](https://github.com/human-centered-computing/nextconfig/tree/main), [NextID](https://github.com/human-centered-computing/nextid).
- Owner/reviewer: to be assigned by the human maintainer. No live configuration or deployment is authorized by this record.

## Purpose and baseline
Maintain independently versioned configuration by institution domain and NextLife module. The founding Harran workspace contains NextLife, NextID and NextRole directories, each with bilingual documentation. Product source and shared images remain in independent public product repositories; no live settings, personal data, password, key or secret exports have been imported.

## Gaps and reuse candidates
- Establish a configuration schema, validated module/version references, institution-specific authorization, secret-reference rules, change approval, backup, rollback and environment separation.
- Reuse Git version history and schema validation; consider native Docker Compose overrides, JSON Schema and existing approved secret-management infrastructure before selecting new tools. Candidates require license, security and compatibility review.
- Coordinate NextID identity mappings with NextRole permission policy and NextLife platform defaults; do not duplicate role authority.
- Private GitHub visibility is not per-folder isolation. If independent institutional operators need restricted access, review separate repositories or a suitable access-controlled configuration store before adding them.
- External users must not have access to another institution's configuration. Credentials and personal exports remain outside Git and public images.

## Proposed sequence and acceptance
1. Review the existing reference configuration without copying secrets or personal exports.
2. Define a synthetic institute configuration, schema and deployment contract; reject invalid, unauthorized and cross-tenant settings.
3. Test a dry run, approval, deployment and rollback in a non-production environment; document exact revision and independent evidence in NextSecurity.
4. Measure configuration time, errors, recovery and access separation; human benefit only after actual evidence. Any real institutional setup requires separately authorized scope and institution owner.

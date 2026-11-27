# NextVoice — current state and future analysis

- Plan ID: NV-A01 (analysis supplement; does not supersede existing implementation milestones)
- Status: Proposed — analysis only, 2026-11-27
- Proposed priority: P1 (dependency-driven, subject to human review; no deadline)
- Decision owner: HCC human maintainer; accountable owner and independent reviewer to be recorded before implementation.
- Evidence: [Framework specification](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextVoice) · [Existing roadmap](README.md) · [surveyjs/survey-library](https://github.com/surveyjs/survey-library)

## What and why
Individual feedback and human outcome inputs. Human benefit must be defined before implementation and independently checked afterward.

## Verified documentation / source baseline and gaps
Proposed individual-level input service. HCC workspace documentation is not a tested integrated service. Where a personal Core or app exists, compare its actual source revision and modifications before any migration; nothing is copied by this review.

## Reuse, alternatives and original development
- **Candidate(s), not final selection:** SurveyJS form library (MIT) or approved NextForm interface; native service for feedback lifecycle and confidential records.
- **HCC-specific work:** Response/task/project assessments, accessibility, consent, baseline and follow-up; separate personal feedback from group surveys.
- **Dependencies:** NextForm, NextTask, NextProject, NextResult. Maintain independent ownership, stable interfaces, and no duplicate systems of record.

## Future sequence (not authorized)
1. Inventory exact revisions, upstream history, license/edition/transitive dependencies, patches, current issues and maintenance, security, cost/resource requirements and product boundaries.
2. Compare the candidate(s) with native implementation or no-build reuse; review accessibility, privacy, localization, data portability and upgrade/rollback. Record a human-approved ADR with version pins, rejection criteria and ownership.
3. Define a small synthetic or permission-reviewed pilot, baseline, beneficiary group, exact acceptance thresholds and independent reviewer prior to development authorization. Execute only in the product repository after separate authorization.

## Acceptance and human benefit
Feedback has three assessed tracks; no unnecessary task/project; protect identities; measure response time and user success. Record actual baseline, results, uncertainty, harms, resource cost and limitations; classify human benefit as expected, observed or independently verified. Reject unresolved rights/security issues; do not equate completed software with benefit.

## Result and next step
Initial source/document review and candidate assessment only; no source checkout/build/runtime/license opinion, migration, procurement or deployment is claimed. Maintain this file alongside the project roadmap and record later decisions, evidence and authorization separately.

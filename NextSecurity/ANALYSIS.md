# NextSecurity — independent test and security project analysis
- Plan ID: NSE-A01
- Status: private founding documentation workspace created; implementation remains proposed, 2026-11-27.
- Accountable owner: HCC human maintainer; [independent repository](https://github.com/human-centered-computing/nextsecurity); independent reviewer to be recorded for specific authorized work.
- Context: [NextDeveloper roles](https://github.com/human-centered-computing/nextdeveloper/blob/main/agents/README.md) and [HCC security policy](https://github.com/human-centered-computing/.github/blob/main/SECURITY.md).

## Purpose
Independent HCC workspace for testing, quality verification and security of every authorized project; both the Test Specialist and Security Specialist in NextDeveloper use this workspace, not separate NextTest. Retain an independent review/decision boundary with NextAudit and human approver; log/monitoring remain NextLog/NextMonitor.

## Proposed operating structure
Root README describes NextSecurity, general test/security standards, safe scope, authorization, evidence and human-benefit criteria. A project-specific folder contains its own test plan, threat model, controlled evidence index, findings/remediation and exact revision verification; use same folder on future reviews. No raw secrets, private exploit details, personal data or protected evidence in public or ordinary Git history. Use approved restricted evidence channel; test only authorized assets and synthetic/staging data. Product fixes stay in product repositories. NextSecurity records findings; NextAudit independently reviews evidence and conflicts; an accountable human authorizes decisions.

## Reuse candidates and future scope
- Functional/integration/regression/performance and accessibility test frameworks chosen per product/language; Maven/JUnit and Playwright candidates when appropriate.
- Supply-chain/static review: [Trivy](https://github.com/aquasecurity/trivy), [Syft](https://github.com/anchore/syft), [Grype](https://github.com/anchore/grype), [Gitleaks](https://github.com/gitleaks/gitleaks), [OWASP Dependency-Check](https://github.com/dependency-check/DependencyCheck).
- Authorized web application testing: [OWASP ZAP](https://github.com/zaproxy/zaproxy), limited to explicitly authorized isolated environments. Candidates only: verify exact versions/licensing, maintenance, scope, false positives and privacy.
- Native orchestration/evidence contracts, test selection, remediation, status and access segregation; no competing log/identity/audit authority.

## Acceptance and impact
Test positive and negative cases, actual security boundaries, failures, reproduction, remediation and exact-revision retest; record latency/resource/false positives and user accessibility. Measure reduced escaped defects, risk exposure and remediation time, user safety and reliability; unresolved severe risks block release, not offset by aggregate scores. No unauthorized scanning or deployment. Human approval and independent review required before implementation.

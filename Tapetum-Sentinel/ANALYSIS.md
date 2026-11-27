# Tapetum-Sentinel — portfolio analysis
- Plan ID: TS-A01
- Status: Proposed / analysis only, 2026-11-27.
- Evidence: [Repository](https://github.com/human-centered-computing/tapetum-sentinel).
- Decision owner: HCC human maintainer; accountable human and independent reviewer pending.

## What and why
Evidence-backed local drone/video intelligence for approved use cases.

## Verified baseline and gap
Architecture scaffold, folders and placeholder tests; no end-to-end verified runtime.

## Reuse and original scope
- Candidates: Existing RetinexTapetum inference, evaluate [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) (AGPL-3.0, weights/license separately), OpenCV candidate, PostgreSQL and local inference via approved NextAI model; review alternatives and model licenses.
- HCC-specific work: Pipeline interfaces for enhancement, detection, tracking, event index and evidence-linked Q&A; human correction/training export, local offline operation, privacy/no unauthorized surveillance.
- Dependencies: Tapetum-Framework, NextAI, NextStorage, NextAudit, NextResult.

## Future sequence and acceptance
1. Inventory versions, licenses, dependencies, risks, costs, alternatives, human need and current evidence.
2. Approve criteria, pilot scope and independent reviewer before implementation. Synthetic/non-sensitive authorized footage; compare raw vs enhanced detection precision/recall, false alarms, latency, traceable frame/timestamp citations and human operator workload; test failure and uncertainty.
3. Record measured outcomes, uncertainty, adverse effects, actual tests and corrections; no claim of benefit or readiness without evidence.

## Result and next step
Source/documentation analysis only; no implementation, release, rights change, deployment or spending authorized. Review and refine this project-specific analysis; maintain historical decisions.

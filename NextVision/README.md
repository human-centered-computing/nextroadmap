# NextVision

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: planning and repository scaffold only. No implementation, deployment, research finding or procurement is asserted. Harran University is the intended first pilot, subject to institutional and ethics approval; begin with synthetic data and later invite farmers on a voluntary basis.**

## Purpose
Independent and reusable image/video processing infrastructure, not a farm-only subsystem or a duplicate of NextView.

## Subsections and scope
Enhancement (RetinexTapetum), detection, segmentation, classification, tracking, video analysis (Tapetum Sentinel), OCR, dataset/model training, evaluation and versioned inference APIs.

## Discussion and research questions
- Does low-light enhancement improve downstream detection and tracking rather than just visual appearance?
- How do models generalize between laboratory, greenhouse, campus, seasonal light and drone images without data leakage?
- What are the accuracy, latency, compute, privacy and false-alarm tradeoffs for edge versus centralized inference?

## Boundaries and responsibilities
Owns visual jobs, model/pipeline version and spatial outputs. NextAI is the provider/model-access layer via API; NextIoT handles camera/device metadata and intake; NextStorage authorized media; NextGeo georeferencing; consuming modules own operational interpretations. Preserve Tapetum projects' independent identities, history and licenses; reuse only reviewed adapters. No biometric surveillance or unreviewed health/disease diagnosis.

## Proposed first milestone
A reproducible synthetic or licensed-image job: raw vs enhanced images, object detection, optional tracking; API job status, model and threshold metadata, reviewed labels, visually verifiable outputs. Batch first; video/edge later.

## Proposed evaluation and acceptance
Proposed: same held-out split across baseline and enhancement; PSNR/SSIM/LPIPS where ground truth exists; mAP, precision/recall, false alarms, tracking IDF1 where applicable, p95 latency and resource per image; no cross-tenant media access. Report confidence and failure cases; no claimed gain without measurements.

## Design dependencies (not runtime integration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextEthics](https://github.com/human-centered-computing/nextethics) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextNotify](https://github.com/human-centered-computing/nextnotify)

**Expected consumers:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextGeo](https://github.com/human-centered-computing/nextgeo)

## Related work and references
- Independent product repository: [NextVision](https://github.com/human-centered-computing/nextvision)
- Canonical analysis: [NVISION-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextVision/ANALYSIS.md)
- Research discussion: [NextAgora / NextVision](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-vision)
- Framework specification: [NextVision](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextVision)

Canonical main links become available after the coordinated documentation pull requests are reviewed and merged.

**Source references (checked 2026-12-06; candidates, not approved versions):**
- [RetinexTapetum / tapetum-framework](https://github.com/human-centered-computing/tapetum-framework)
- [Tapetum Sentinel](https://github.com/human-centered-computing/tapetum-sentinel)
- [OpenCV](https://opencv.org/about/)

Accountable maintainer and independent reviewer are to be recorded before implementation. Prepared with AI assistance; research questions and acceptance targets are proposals, not findings.

HCC default software license: AGPL-3.0. Separate licenses and permissions may apply to models, datasets and imported assets. No third-party code or data has been copied.

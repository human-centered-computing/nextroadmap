# NextIoT

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: planning and repository scaffold only. No implementation, deployment, research finding or procurement is asserted. Harran University is the intended first pilot, subject to institutional and ethics approval; begin with synthetic data and later invite farmers on a voluntary basis.**

## Purpose
Reusable device, gateway and sensor infrastructure for universities, farms and future smart environments.

## Subsections and scope
Device registry; gateway enrollment; time-series observations; connectivity and health; calibration, quality and units; camera metadata; approved rules and safe actuator commands.

## Discussion and research questions
- Which open protocols and gateway designs minimize vendor lock-in and support intermittent rural connectivity?
- How do we distinguish true changes from drift, sensor failure, missing samples and duplicate or late messages?
- How can local safety interlocks, human authorization, audit and offline fallback coexist with automation?

## Boundaries and responsibilities
Owns device identity and raw telemetry. NextIntegration handles external-system adapters; NextMonitor handles service health, not physical observations; NextData catalogs authorized streams; domain modules interpret measurements. NextVision handles image inference. No unrestricted AI-to-actuator path.

## Proposed first milestone
Enroll two synthetic devices in isolated campus and farm tenants, simulate temperature, soil moisture, inverter readings and outages; chart streams with unit and quality status; send one simulated alert through NextNotify. No physical commands in the first release.

## Proposed evaluation and acceptance
Proposed: reject every cross-tenant access and invalid unit; detect 100% of injected offline events; replay a 30-minute disconnection without duplicate persisted event IDs; document latency p50/p95, data completeness and maintenance burden. Measure farmer/operator completion time against a manual log baseline.

## Design dependencies (not runtime integration)
[NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextMonitor](https://github.com/human-centered-computing/nextmonitor) · [NextLog](https://github.com/human-centered-computing/nextlog)

**Expected consumers:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextGeo](https://github.com/human-centered-computing/nextgeo)

## Related work and references
- Independent product repository: [NextIoT](https://github.com/human-centered-computing/nextiot)
- Canonical analysis: [NIOT-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextIoT/ANALYSIS.md)
- Research discussion: [NextAgora / NextIoT](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-iot)
- Framework specification: [NextIoT](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextIoT)

Canonical main links become available after the coordinated documentation pull requests are reviewed and merged.

**Source references (checked 2026-12-06; candidates, not approved versions):**
- [OASIS MQTT 5.0](https://www.oasis-open.org/standard/mqtt-v5-0-os/)
- [Eclipse Mosquitto](https://mosquitto.org/)
- [OGC SensorThings API](https://www.ogc.org/standards/sensorthings/)

Accountable maintainer and independent reviewer are to be recorded before implementation. Prepared with AI assistance; research questions and acceptance targets are proposals, not findings.

HCC default software license: AGPL-3.0. Separate licenses and permissions may apply to models, datasets and imported assets. No third-party code or data has been copied.

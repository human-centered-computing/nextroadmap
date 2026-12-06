# NextEnergy

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: planning and repository scaffold only. No implementation, deployment, research finding or procurement is asserted. Harran University is the intended first pilot, subject to institutional and ethics approval; begin with synthetic data and later invite farmers on a voluntary basis.**

## Purpose
A shared energy management and research service for campus buildings and farms, beginning with photovoltaic monitoring.

## Subsections and scope
PV asset and meter model; generation, imports, exports, consumption, storage state; energy balance and yield; forecasts; abnormal output, maintenance and cost scenarios.

## Discussion and research questions
- Can measured inverter/meter data be reconciled with location-based PVGIS estimates, weather and uncertainty?
- Which interventions improve self-consumption and energy per useful output without shifting costs or affecting reliability?
- What evidence distinguishes dirty modules, shading, weather and equipment faults?

## Boundaries and responsibilities
Owns energy-domain metrics and scenarios; NextIoT provides telemetry and safe command channel; NextGeo supplies site context; NextVision provides approved visual evidence; NextAI supplies optional models through API. No unapproved grid dispatch, tariff promises, battery control or electrical engineering certification.

## Proposed first milestone
Synthetic PV array plus consumption meter for one campus site and one farm; read-only dashboard with kW, kWh, daily energy balance, simulated alarms and clearly labeled forecast versus measured data.

## Proposed evaluation and acceptance
Proposed: reconcile synthetic kWh balances within 1% rounding tolerance; flag missing meter data instead of treating it as zero; compare forecast MAE against persistence on held-out days; measure kWh/unit and savings against a verified baseline, not hypothetical revenue.

## Design dependencies (not runtime integration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole)

**Expected consumers:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextWater](https://github.com/human-centered-computing/nextwater)

## Related work and references
- Independent product repository: [NextEnergy](https://github.com/human-centered-computing/nextenergy)
- Canonical analysis: [NENERGY-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextEnergy/ANALYSIS.md)
- Research discussion: [NextAgora / NextEnergy](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-energy)
- Framework specification: [NextEnergy](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextEnergy)

Canonical main links become available after the coordinated documentation pull requests are reviewed and merged.

**Source references (checked 2026-12-06; candidates, not approved versions):**
- [SunSpec Modbus](https://sunspec.org/modbus/)
- [SunSpec specifications](https://sunspec.org/specifications/)
- [JRC PVGIS user manual](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en)

Accountable maintainer and independent reviewer are to be recorded before implementation. Prepared with AI assistance; research questions and acceptance targets are proposals, not findings.

HCC default software license: AGPL-3.0. Separate licenses and permissions may apply to models, datasets and imported assets. No third-party code or data has been copied.

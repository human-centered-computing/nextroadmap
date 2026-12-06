# NextWater

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: planning and repository scaffold only. No implementation, deployment, research finding or procurement is asserted. Harran University is the intended first pilot, subject to institutional and ethics approval; begin with synthetic data and later invite farmers on a voluntary basis.**

## Purpose
Shared resource and water management for university sites and farms, including reservoirs, wells, irrigation and conservation.

## Subsections and scope
Sources, reservoirs, meters, water level, pressure, flow and quality observations; storage balance, leak/anomaly flags, irrigation delivery schedules and pumping energy.

## Discussion and research questions
- Can flow/level measurements and a mass balance distinguish leakage from planned irrigation and sensor errors?
- What is the water and energy tradeoff of scheduling pumping with PV production while protecting availability?
- How can crop water demand and quality estimates be validated against field and laboratory evidence?

## Boundaries and responsibilities
Owns water-domain assets, volume balances and delivery proposals; NextIoT owns raw signals and safe actuation, NextEnergy energy accounting, NextGeo site geometry, NextAgro crop-specific demand/agronomy. No water safety certification, direct chemical dosing, uncontrolled pump/valve action or mixing of drinking, swimming, fish and irrigation circuits.

## Proposed first milestone
Simulated well, reservoir, inflow/outflow and irrigated zones; volume balance, low-level and leak alerts; compare manual and PV-aware schedule in simulation. Sensor values tagged measured/estimated/lab-confirmed.

## Proposed evaluation and acceptance
Proposed: synthetic balance reconciles within 2% fixture tolerance; detect predefined leak and low-level scenarios, block commands when level/pressure missing or invalid; test local override; compare m³ and kWh/m³ with baseline without reducing delivered water or safety.

## Design dependencies (not runtime integration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole)

**Expected consumers:** [NextAgro](https://github.com/human-centered-computing/nextagro)

## Related work and references
- Independent product repository: [NextWater](https://github.com/human-centered-computing/nextwater)
- Canonical analysis: [NWATER-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextWater/ANALYSIS.md)
- Research discussion: [NextAgora / NextWater](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-water)
- Framework specification: [NextWater](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextWater)

Canonical main links become available after the coordinated documentation pull requests are reviewed and merged.

**Source references (checked 2026-12-06; candidates, not approved versions):**
- [EPA EPANET](https://www.epa.gov/water-research/epanet)
- [FAO CROPWAT](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [FAO WaPOR](https://www.fao.org/land-water/resources/tools/databases/wapor/en)

Accountable maintainer and independent reviewer are to be recorded before implementation. Prepared with AI assistance; research questions and acceptance targets are proposals, not findings.

HCC default software license: AGPL-3.0. Separate licenses and permissions may apply to models, datasets and imported assets. No third-party code or data has been copied.

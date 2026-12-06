# NextAgro

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: planning and repository scaffold only. No implementation, deployment, research finding or procurement is asserted. Harran University is the intended first pilot, subject to institutional and ethics approval; begin with synthetic data and later invite farmers on a voluntary basis.**

## Purpose
Human-centered university–farmer platform: academic knowledge and permitted field evidence support practical production and measurable benefit. Harran University is the intended first pilot, subject to institutional authorization; farmers are the subsequent external users.

## Subsections and scope
University panel (research sites, reviewed advisory cases, consented datasets, experiments and outcome review); farmer panel (Farm, Soil, Water, Climate, Vision, Energy, Advisor, Support, Market, Performance); academic research and multilingual accessible mobile/offline experience.

## Discussion and research questions
- Can university-reviewed, explainable recommendations help farmers improve production and reduce avoidable water/energy/input use compared with current practice?
- How can farmers with and without sensors access equitable support, including text/voice, low connectivity and human escalation?
- How can advice, official grant eligibility sources and outcomes be traced without taking farmers' data control or misrepresenting causal evidence?

## Boundaries and responsibilities
Owns agricultural context (farm/plot, crop/season, tasks, advice, support case, outcomes); consumes NextIoT, NextEnergy, NextVision, NextGeo and NextWater APIs rather than recreating them. NextAI advisory only; lab-confirmed soil analysis is distinct from sensor estimates; no automatic pesticide or fertilizer dosing, grant entitlement guarantee, application submission or sharing without authorization. University and farmer tenant records are separate; research uses explicit permitted datasets, withdrawal and minimum disclosure.

## Proposed first milestone
Synthetic Harran campus greenhouse and farmer case, authorized role-scoped panels; show soil/water/energy/vision observations with provenance; create an advisory request through NextVoice, expert review and farmer-readable recommendation, follow-up and NextResult evaluation; support portal links with source date and human review. No live devices, farmer data or grants applied.

## Proposed evaluation and acceptance
Proposed: farmer and university roles cannot read each other's restricted data; complete one simulated advisory case from request to independently reviewed closure; all recommendations link evidence and confidence, all grants link official dated sources. Compare time to useful response, kg/m², water m³/kg, energy kWh/kg and net input costs against pre-defined baseline with uncertainty; monitor accessibility, false alerts, unequal outcomes and burden.

## Design dependencies (not runtime integration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextID](https://github.com/human-centered-computing/nextid) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextOrg](https://github.com/human-centered-computing/nextorg) · [NextVoice](https://github.com/human-centered-computing/nextvoice) · [NextApproval](https://github.com/human-centered-computing/nextapproval) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextResult](https://github.com/human-centered-computing/nextresult) · [NextArticle](https://github.com/human-centered-computing/nextarticle) · [NextEthics](https://github.com/human-centered-computing/nextethics)

## Related work and references
- Independent product repository: [NextAgro](https://github.com/human-centered-computing/nextagro)
- Canonical analysis: [NAGRO-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextAgro/ANALYSIS.md)
- Research discussion: [NextAgora / NextAgro](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-agro)
- Framework specification: [NextAgro](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAgro)

Canonical main links become available after the coordinated documentation pull requests are reviewed and merged.

**Source references (checked 2026-12-06; candidates, not approved versions):**
- [FAO WaPOR agricultural productivity](https://www.fao.org/land-water/resources/tools/databases/wapor/en)
- [FAO Crop Water Requirements](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [Türkiye Ministry of Agriculture rural development portal](https://kirsalkalkinma.tarimorman.gov.tr/)

Accountable maintainer and independent reviewer are to be recorded before implementation. Prepared with AI assistance; research questions and acceptance targets are proposals, not findings.

HCC default software license: AGPL-3.0. Separate licenses and permissions may apply to models, datasets and imported assets. No third-party code or data has been copied.

- [Shared university–farmer architecture (EN)](INTEGRATION.md) · [Türkçe](INTEGRATION.tr.md)

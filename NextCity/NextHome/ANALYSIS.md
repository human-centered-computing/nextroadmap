# NextHome — project analysis
- **ID/revision:** NCITY-HOME-01 / initial, 2026-12-07; Proposed, analysis only.
- Canonical project directory: NextCity/NextHome; parent [NextCity](../ANALYSIS.md). Product repository not established; no source implementation authorized.
- Accountable human, technical/safety reviewers and operating owner: unassigned; AI-assisted analyst draft.
- Verified baseline: NextRoadmap main `c101f3aace16b8fb2124a19101a7bd1360b5338f` contains neither NextCity nor NextHome directory; NextAgora main `96be0bf5e7063d5602202ba5085591314e1d56e3` contains human-centered-city. Accessible organization search found no standalone NextCity/NextHome repository. No house, meter, hardware, budget, runtime or local permits verified.
- Related [framework](../../NextLife-Framework/ANALYSIS.md), [software standards](../../SOFTWARE-STANDARDS.md), [NextCity](../ANALYSIS.md). Public Agora research is linked in the accompanying PR; keep private analysis and household data out of Agora.

## 1. Human need and goal
Safe and affordable household fulfillment of electricity/heat, safe water, varied food, hygiene, communications, essential supplies and waste handling. Reduce resource dependence, waste, interruption risk and bills without deprivation, undue labor or exclusion. Consider households with children, older/disabled residents, tenants and low income. Self-sufficiency means measured resilience plus trustworthy external/community support rather than compulsory off-grid living. Harran/Şanlıurfa is a candidate study environment, not a selected property.

## 2. Current state and gaps
No actual consumption, solar yield, rainfall capture, water quality, crop production, costs or supply interruption evidence. Obtain voluntary 12 months of bills where available, 30 days of baseline measurements, dwelling and occupancy class, roof/space and local climate data, accessible resident-defined essential needs. MGM city climatology indicates long dry summers; seasonal simulation is necessary ([resource model](RESOURCE-BALANCE.md)). Do not collect exact addresses or presence patterns for planning. No legal/compliance claim; seek local professional and regulatory review.

## 3. Alternatives and reuse
| Alternative | Benefit | Limitation / evidence gate |
|---|---|---|
| No new software; bills and paper inventory | Lowest cost; accessible baseline | Limited granularity; valuable comparison |
| Passive improvements/leak repairs and inventory first | Lower demand; low technology dependency | Fit, affordability and comfort need assessment |
| Existing home monitoring e.g. [Home Assistant](https://www.home-assistant.io/docs/energy/) | Documented energy, water, storage/production views; local gateway candidate | Exact release, license, dependencies, security/maintenance and device support must be pinned and reviewed; no integration tested |
| NextLife API integration via read-only adapters | Shared authentication, data provenance, review, reporting | Proposed contracts only; avoid rebuilding an existing gateway |
| Native NextHome domain model | Resource balances, stock continuity, scenario assumptions, privacy-preserving city aggregates | Develop only demonstrably missing functionality after reuse review |
| Community/shared assets | Apartment/renter participation and backstop | Governance, local rules, fair allocation and providers need approval |

Use upstream/Core separation and applicable licenses/notices; no candidate Core version selected, no vendor lock-in assumed. Compare whole-life installation, operation, subscription, maintenance, replacement, waste and labor costs in local currency; no price or savings claim without dated quotes. Retain non-digital access.

## 4. Product and architecture
[Architecture](ARCHITECTURE.md) and [requirements](REQUIREMENTS.md). Resource ledger for consumption, generation, import/export, storage levels and source quality; supply chain inventory, expiration, alternative provider; simulation isolates forecast from measured data. Local-first read-only gateway/manual input; household retains control; NextCity sees only consented, screened aggregates. NextID/NextRole access, NextConfig household/institution-specific policy, NextIntegration/NextCollect ingestion, NextData/NextStorage/NextLog/NextAudit data and review, NextAI optional explainable suggestions; NextReport/NextView/NextResult outcomes and NextVoice resident feedback. Contracts are proposals and must be verified; devices operate safely without central services. No autonomous purchases, appliance/pump switching or exposure of household routines. Avoid mandatory sensors, rankings or open surveillance.

Electricity: efficiency, passive cooling, solar/storage and priority loads, grid fallback; professional electrical/fire/structural design. Water: demand/leaks, approved non-potable rain capture, carefully reviewed greywater separation, drinking-water independence; no unsafe reuse. Food: plan/preserve safely, climate-fit balcony/garden, irrigation efficiency, composting, external staples. Supply: inventory and expiry, local producers, repair/reuse, diversified sources, shared tools, reliable public services. Physical installation, licensing and supplier arrangements are separate authorizations.

## 5. Work sequence
[Pilot roadmap](PILOT-ROADMAP.md): P0 consent, safety, source and accessibility gates; P1 synthetic balances, observed baseline and alternative evaluation; P2 voluntary low-risk pilot and independent evaluation; city aggregation only after privacy acceptance. No date/owner commitment. Physical hardware and product development require separate scoped approval.

## 6. Acceptance and impact
See [requirements](REQUIREMENTS.md). Compare weather/occupancy-adjusted consumption and total cost against baseline, measure safe critical-load coverage and outage recovery, potable/non-potable distinction, crop-specific contribution and water/labor per kg, essential stock coverage and alternate suppliers, waste mass, self-reported comfort and workload. Candidate pilot targets are set with residents *after* baseline, not claims. No harmful reductions in water, food or heat protection, no unsafe installation, no unauthorized household disclosure, no lost fallback. Independent specialists review assumptions and evidence, and residents can decline or exit. Report failure and uncertainty as well as benefits.

## 7. Decision
Proposed household-first NextCity study, not a deployed home automation or city service. Reviewers, source revisions for candidates, site/permit evidence, cost estimates, accountable owner and exact accepted revision remain pending. No personal data, credentials or actual installation. Human review and separate developer/physical implementation authorization required.

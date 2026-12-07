# NCITY-HOME-01 — testable requirements
Proposed, not implemented. P0 safety gates precede all live integrations.

| ID | Priority | Requirement | Acceptance |
|---|---|---|---|
| NH-01 | P0 | Consent, household-scoped access, correction/export/deletion, offline/manual alternative | Unauthorized account denied; revoke sharing; manual flow tested |
| NH-02 | P0 | Preserve safe water, essential loads, food, thermal comfort and external fallback | Safety specialist review; no automated deprivation or emergency guarantee |
| NH-03 | P0 | Read-only by default; no physical command or purchase API in pilot | Attempted write/actuation rejected; local devices unaffected during outage |
| NH-04 | P0 | Safe potable/non-potable boundary | Distinct source/usage classes; cross-connection risk flagged; no potable claim for untreated runoff |
| NH-05 | P1 | Measure resource flows with units, timestamp, provenance and quality | Duplicate/stale/missing/sensor-reset cases; never treat missing as zero |
| NH-06 | P1 | Electricity balances and load priority incl. imports/exports/storage losses | Synthetic hourly balance, no double counting, outage assumptions displayed |
| NH-07 | P1 | Monthly water balance and leak indicators | Dry month/overflow/empty tank tests; no estimate presented as measurement |
| NH-08 | P1 | Food production and safe stock tracking | Crop-specific kg, irrigation, effort, expiry and source data; no claim of full nutrition |
| NH-09 | P1 | Basic supply inventory and alternative providers | Days-of-cover with missing/zero usage handled; expiration and backup supplier recorded |
| NH-10 | P1 | Compare passive efficiency, home production, storage, shared and external supply | Assumptions, uncertainty and lifecycle costs visible; no fabricated tariffs |
| NH-11 | P1 | Accessible multilingual interface | EN/TR/DE/AR labels, RTL, keyboard/screen-reader/manual workflow evaluation |
| NH-12 | P1 | Waste/reuse/repair tracking | Consistent mass/item units, hazardous waste excluded from compost |
| NH-13 | P0 | NextCity opt-in aggregate with disclosure control | Small-cell suppression, revocation, no raw address/readings; threat review |
| NH-14 | P1 | Resilience and harm dashboard | Seasonal coverage, cost, labor, comfort and gaps; no household score/ranking |
| NH-15 | P1 | Independent operation, failure handling and audit | Simulated network loss, stale data, local safe fallback, recovery and audit replay |
| NH-16 | P2 | Evaluate pilot against resident-agreed targets and baseline | Independent evidence, limitations and adverse effects; consented summary only |

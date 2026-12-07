# Illustrative resource balance — Harran candidate
Synthetic scenarios only; not equipment capacity advice, quotes, or measured household results.

## Energy
Estimate monthly PV generation = installed kWp × modeled monthly specific yield (kWh/kWp). Example: assumed 3 kWp × 120 = 360 kWh vs 300 kWh demand. This ratio is not self-sufficiency. For each interval allocate generation to direct load, permitted storage, export/curtailment; track grid import, battery charge/discharge and losses. Self-sufficiency = locally supplied demand / total demand; self-consumption = local generation used on-site / total generation (state storage attribution). Divide only when denominator > 0. Battery capacity and outage capability depend on load power, inverter, usable state of charge and safety. No sizing/installation claim. [PVGIS](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en) for site estimate; [DOE resilience](https://www.energy.gov/cmei/systems/solar-and-resilience-basics) for outage limitations.

## Water
[MGM Şanlıurfa climatology, 1929–2025](https://www.mgm.gov.tr/veridegerlendirme/il-ve-ilceler-istatistik.aspx?k=A-&m=SANLIURFA): 456.2 mm/year sum of monthly averages, not actual Harran site. Assumed eligible roof 100 m², collection factor 0.8: monthly gross collectible liters = monthly rain × 80. Tank, losses, demand and overflow reduce usable water.
| Month | mm | Illustrative liters |
|---|---:|---:|
| Jan | 85.4 | 6832 |
| Feb | 68.2 | 5456 |
| Mar | 64.9 | 5192 |
| Apr | 48.5 | 3880 |
| May | 26.8 | 2144 |
| Jun | 4.2 | 336 |
| Jul | 2 | 160 |
| Aug | 3 | 240 |
| Sep | 4.6 | 368 |
| Oct | 25.3 | 2024 |
| Nov | 44.6 | 3568 |
| Dec | 78.7 | 6296 |
| Total | 456.2 | 36496 |

Illustrative non-potable demand 50 L/day is 1,550 L in July vs 160 L collectible: 1,390 L gap before pre-existing storage. Do not infer tank capacity from annual averages. At daily or finer steps simulate available = prior stock + captured volume - losses; used = min(available, approved demand), overflow = max(0, available - used - capacity), next stock = available - used - overflow, shortage = demand - used. Validate ordering at finer resolution and nonnegative stock/losses. Safe drinking-water and hygiene needs remain protected. [CDC rainwater safety](https://www.cdc.gov/drinking-water/about/collecting-rainwater-and-your-health-an-overview.html).

## Food and supply chain
Example for one crop only: 4 kg safe edible harvest / 10 kg consumption = 40% of that crop's demand, not a share of total nutrition. Water efficiency = irrigation liters per kg edible crop; compare space, labor, waste and seasonal variance. Inventory coverage = usable stock / daily need for each item where defined (e.g. 6 units / 1 unit/day = 6 days); subtract expired/unusable supplies. Track supplier alternatives, replenishment lead time, criticality and failure modes; no autonomous order or hoarding. [FAO home gardening](https://www.fao.org/4/X0051T/X0051T02.htm).

## Alternatives and equity
Apartment (no exclusive roof, use building/shared options, small container garden if appropriate, basic leak repair and pantry); house (assess roof, garden and non-potable capture); neighborhood (shared resources, local growers, service backup; consented aggregate only). Compare capital and ongoing cost, replacements, labor, safe service quality and comfort. Stress-test dry month, hot summer, PV outage, meter loss, delivery delay. No costs or site yield validated.

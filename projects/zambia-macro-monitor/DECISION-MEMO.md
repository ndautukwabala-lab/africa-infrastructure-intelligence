# Zambia power reliability: what would justify the investment?

**Decision:** Should a project team commission a full feasibility study for a targeted solar-plus-storage reliability project, or investigate other ways to serve constrained feeders first?

**Recommendation:** Fund the feeder and demand study, not procurement. Test the additional electricity the project can deliver against a realistic no-project baseline and compare against alternatives such as feeder upgrades or demand management. If the downside case does not pass, redesign before advancing.

## Observed evidence versus model assumptions

The companion [electricity dashboard](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/docs/) shows that Zambia had a 49.0 percentage-point rural–urban access gap in 2024. Connection rates do not measure continuity of service. The [World Bank Zambia Economic Update](https://www.worldbank.org/en/country/zambia/publication/powering-zambia-s-transformation-from-electricity-crisis-to-catalyst-for-growth-and-jobs) documents drought-related power constraints and the case for diversification. Neither source validates the illustrative project inputs. The [AIIB Energy Sector Strategy](https://www.aiib.org/en/policies-strategies/strategies/sustainable-energy-asia/.content/index/_download/AIIB-Energy-Sector-Strategy-Update_Final_Nov-2022.pdf#page=26) discusses economic evaluation, externalities and climate risk. This work is independent and does not represent an appraisal by either institution.

| Scenario | Incremental MWh/year | Economic NPV at 9% | Break-even welfare value/kWh |
|---|---:|---:|---:|
| Base | 6,300 | +$9.9m | $0.43 |
| Low dispatch | 3,600 | −$4.8m | $0.75 |
| 25% capital overrun and two-year delay | 6,300 | +$0.2m | $0.60 |
| Combined downside | 3,600 | −$12.2m | $1.04 |

At an illustrative $0.60/kWh welfare value, the minimum incremental energy is **4,485 MWh/year** at base costs and **6,256 MWh/year** with the overrun and delay. The latter leaves little room below the assumed 6,300 MWh. Economic NPV is social value net of resource costs, not utility cash flow. The illustrative discount rates are not institution hurdle rates.

## Method and limits

- Without the project, include funded upgrades and already-available service. Net out overlap with that service: base 7,000 MWh gross delivered × 90%; low dispatch 4,500 × 80%. These are scenarios, not dispatch forecasts.
- In constant USD: $20m initial economic capex, $0.5m annual operating cost, 20 operating years, capex charged at year zero. Delayed cases shift operating flows by two years. PV benefits are incremental kWh × assumed net welfare per kWh × discount factor. Break-even value is PV costs ÷ PV incremental kWh.
- Battery replacement/degradation, emissions, integration, land, safeguards, residual value and distributional effects are not modelled. Compare full lifecycle alternatives once data are available. Do not treat a tariff as economic benefit or double-count welfare and avoided outage losses.

| Evidence to collect | What it decides |
|---|---|
| Hourly feeder outages, load, funded upgrades and grid constraints from the utility | Whether dispatch adds enough reliable energy after overlaps |
| Household and firm surveys, coping costs and recovery behaviour | What reliable supply is worth to different users |
| Engineering quantities, battery lifetime, schedule and bids | Whether the cost-and-delay downside remains credible |
| Mapping of public facilities and underserved users, with consultations | Who actually benefits, and whether affordability limits usage |

Run `python3 appraisal.py` to regenerate [twelve scenario results](scenarios.csv). The browser tool varies welfare value and discount rate. The original macro monitor remains descriptive context.


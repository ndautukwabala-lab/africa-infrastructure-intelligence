"""Illustrative economic screening, NOT a feasibility study."""
import csv
from pathlib import Path

YEARS = 20
CAPEX = 20_000_000
OM = 500_000
VALUE = 0.60  # constant USD per incremental kWh, hypothetical net welfare
CASES = (
    # Name, annual delivered MWh before overlap, overlap, cost multiplier, delay years
    ("Base", 7000, .10, 1.0, 0),
    ("Low dispatch", 4500, .20, 1.0, 0),
    ("Cost and delay stress", 7000, .10, 1.25, 2),
    ("Combined downside", 4500, .20, 1.25, 2),
)
RATES = (.06, .09, .12)

def screen(case, rate, value=VALUE):
    name, mwh, overlap, multiple, delay = case
    factor = sum((1 + rate)**(-y) for y in range(1 + delay, 1 + YEARS + delay))
    net_kwh = mwh * 1000 * (1-overlap)
    cost_pv = CAPEX * multiple + OM * factor
    benefit_pv = net_kwh * value * factor
    return {
        "scenario": name, "discount_rate": rate, "incremental_mwh_per_year": net_kwh/1000,
        "capital_cost_usd": CAPEX*multiple, "delay_years": delay,
        "enpv_usd": round(benefit_pv-cost_pv,2),
        "break_even_usd_per_kwh": round(cost_pv/(factor*net_kwh),4),
        "required_incremental_mwh_per_year": round(cost_pv/(factor*value*1000),2),
    }

def run():
    rows = [screen(case, rate) for case in CASES for rate in RATES]
    base, low, stress, downside = (screen(c, .09) for c in CASES)
    assert base["enpv_usd"] > low["enpv_usd"] > downside["enpv_usd"]
    assert base["enpv_usd"] > stress["enpv_usd"] > downside["enpv_usd"]
    assert screen(CASES[0], .06)["enpv_usd"] > base["enpv_usd"] > screen(CASES[0],.12)["enpv_usd"]
    for c in CASES:
        assert abs(screen(c,.09,screen(c,.09)["break_even_usd_per_kwh"])["enpv_usd"]) < 3_000
    with Path(__file__).with_name("scenarios.csv").open("w", newline="") as f:
        w = csv.DictWriter(f,rows[0])
        w.writeheader()
        w.writerows(rows)
    for row in rows:
        print(row)
if __name__ == "__main__":
    run()


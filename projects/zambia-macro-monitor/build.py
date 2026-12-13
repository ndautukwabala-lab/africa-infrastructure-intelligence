import csv, json, math, statistics, sys
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
SERIES = {"growth":"NY.GDP.MKTP.KD.ZG","inflation":"FP.CPI.TOTL.ZG","investment":"NE.GDI.FTOT.ZS"}
COUNTRIES = ("ZMB","BWA","NAM","TZA","ZAF")
YEARS = range(2015, 2026)

def assemble(fetch):
    rows = {(c,y):{"country":c,"year":y} for c in COUNTRIES for y in YEARS}
    metadata = {}
    for key, indicator in SERIES.items():
        query = f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}/indicator/{indicator}?date=2015:2025&format=json&per_page=100"
        info, values = fetch(query)
        metadata[key] = {"indicator":indicator,"url":query,"source_updated":info.get("lastupdated")}
        pairs = set()
        for v in values:
            pair = (v["countryiso3code"],int(v["date"]))
            assert v["indicator"]["id"] == indicator and pair in rows and pair not in pairs, (indicator,pair)
            number = v["value"]
            assert number is None or isinstance(number,(float,int)) and math.isfinite(number)
            rows[pair][key] = number
            pairs.add(pair)
        assert pairs == set(rows), (indicator, set(rows) - pairs)
    return {"sources":metadata,"rows":list(rows.values())}

def fetch(url):
    with urlopen(Request(url,headers={"User-Agent":"Portfolio WDI reproducibility script"}),timeout=25) as response:
        return json.load(response)

def write(data):
    (ROOT/"data.js").write_text("const SNAPSHOT = "+json.dumps(data, allow_nan=False,separators=(",",":"))+";\n")
    with (ROOT/"observations.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,["country","year",*SERIES])
        w.writeheader()
        w.writerows(data["rows"])

if __name__ == "__main__":
    data = assemble(fetch)
    write(data)
    for key in SERIES:
        vals = {r["country"]:r[key] for r in data["rows"] if r["year"]==max(YEARS)}
        peers = [v for c,v in vals.items() if c!="ZMB" and v is not None]
        print(key, vals, "peer median", statistics.median(peers) if peers else None)
    print("Null cells:",sum(r[k] is None for r in data["rows"] for k in SERIES))


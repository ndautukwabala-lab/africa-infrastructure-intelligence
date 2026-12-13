# Zambia Macro Monitor

**Decision lab:** [Power reliability appraisal](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/zambia-macro-monitor/power-reliability.html) · [Methods and findings](DECISION-MEMO.md). A positive base case is not enough: lower delivered energy pushes the illustrative economic NPV below zero.

[**Open the interactive monitor**](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/zambia-macro-monitor/)

**Question:** Did Zambia’s real growth, consumer price inflation and fixed investment move together relative to selected regional peers?

**2024 snapshot:** Zambia’s real GDP growth was **3.8%**, above the four-peer median of **2.2%**. Consumer inflation was also higher (**15.0% vs 3.6%**), while fixed investment was a smaller share of GDP (**21.6% vs 26.2%**). Zambia’s stronger growth in that year did not coincide with lower inflation or a higher fixed investment share compared with this benchmark.

### Data and method

- World Bank World Development Indicators, retrieved **13 December 2026**. [Real GDP growth](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG), [consumer inflation](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) and [gross fixed capital formation](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS).
- 2015–2024 inclusive; Zambia, Botswana, Namibia, South Africa and Tanzania. These are selected peers, not a statistically matched control group. The median is unweighted and shown only if at least three of four peers report a value.
- The build checks country-year uniqueness, complete expected keys and finite observations. Missing values remain null, never zero. This snapshot has 50 unique country-year rows and 150 reported indicator observations.
- Fixed investment is economy-wide, not infrastructure-specific; the comparison is descriptive, not causal. Published WDI values can be revised.

### Reproduce

Run `python3 build.py` from this directory to rebuild the CSV and dashboard data from the current API. Open `index.html` in a browser. The checked-in [CSV](observations.csv) preserves the snapshot; `data.js` also records source update metadata. Python standard library only.


# Zambia Macro Monitor

**Decision lab:** [Power reliability appraisal](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/zambia-macro-monitor/power-reliability.html) · [Methods and findings](DECISION-MEMO.md). A positive base case is not enough: lower delivered energy pushes the illustrative economic NPV below zero.

[**Open the interactive monitor**](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/zambia-macro-monitor/)

**Question:** Did Zambia’s real growth, consumer price inflation and fixed investment move together relative to selected regional peers?

**Latest shared year:** World Bank WDI reports 2025 growth (**3.8%** vs **1.4%** peer median) and consumer inflation (**13.9%** vs **3.3%**) for Zambia. Zambia’s 2025 fixed investment share is missing in this vintage, so the top cards show 2024 for that indicator. Peer observations in 2025 remain visible wherever available.

**2024 snapshot:** Zambia’s real GDP growth was **3.8%**, above the four-peer median of **2.2%**. Consumer inflation was also higher (**15.0% vs 3.6%**), while fixed investment was a smaller share of GDP (**21.6% vs 26.2%**). Zambia’s stronger growth in that year did not coincide with lower inflation or a higher fixed investment share compared with this benchmark.

### Data and method

- World Bank World Development Indicators, retrieved **13 December 2026**. [Real GDP growth](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG), [consumer inflation](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) and [gross fixed capital formation](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS).
- 2015–2025 inclusive; Zambia, Botswana, Namibia, South Africa and Tanzania. These are selected peers, not a statistically matched control group. The median is unweighted and shown only if at least three of four peers report a value.
- The build checks country-year uniqueness, complete expected keys and finite observations. Missing values remain null, never zero. This snapshot has 55 unique country-year rows and 164 reported indicator observations; one cell is missing.
- Fixed investment is economy-wide, not infrastructure-specific; the comparison is descriptive, not causal. Published WDI values can be revised.

### Reproduce

Run `python3 build.py` from this directory to rebuild the CSV and dashboard data from the current API. Open `index.html` in a browser. The checked-in [CSV](observations.csv) preserves the snapshot; `data.js` also records source update metadata. Python standard library only.


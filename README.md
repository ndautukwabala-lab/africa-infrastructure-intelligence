# Africa Electricity Access | 2024

**[View the live interactive dashboard](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/docs/)** to explore 54 countries, switch between access rates and estimated populations without electricity, and see the Zambia comparison.

In Zambia, **31.3% of the rural population** had access to electricity in 2024, compared with **80.3% of the urban population**. That is a **49.0 percentage-point gap** behind a national access rate of **53.6%**.

![Zambia electricity access in 2024: 31.3% rural, 80.3% urban, a gap of 49.0 percentage points.](zambia-electricity-access-2024.png)

## More portfolio projects

**New decision tools:** [Power reliability appraisal](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/zambia-macro-monitor/power-reliability.html) · [Training slot planner](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/workforce-training-assurance/planner.html).

- **[Zambia Macro Monitor](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/zambia-macro-monitor/)** · [Python and methodology](projects/zambia-macro-monitor/) · Compare growth, inflation and fixed investment with four selected regional peers.
- **[Workforce Training Assurance](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/workforce-training-assurance/)** · [SQL and validation](projects/workforce-training-assurance/) · Find missing, expired and soon-to-expire training in a fictional workforce.

- **[Impact Evaluation](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/impact-evaluation/)** · [Source](https://github.com/ndautukwabala-lab/impact-evaluation-sample-kwabala) · Trace the simulated trial from sample checks to a cluster-adjusted treatment estimate.
- **[Energy Data Engineering](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/energy-data-engineering/)** · [Source](https://github.com/ndautukwabala-lab/energy-data-engineering) · See what passes, fails or needs review as energy data moves through an ETL pipeline.
- **[Chest X-ray Classification](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/xray-classification/)** · [Source](https://github.com/ndautukwabala-lab/Convolution-Neural-Networks-Pnemonia-Dectection-) · Explore recorded notebook metrics and the limits of a single test split.

[Open the six-project portfolio](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/).

## What the notebook shows

- **Africa map:** National electricity-access rates across 54 African UN member countries.
- **Top 10 by estimated population without access:** A measure of the size of the gap, not a ranking of investment opportunities.
- **Zambia spotlight:** National access and an estimated **9.9 million people without access** in 2024, with a comparison to four selected neighbours: Malawi, Mozambique, Tanzania and Zimbabwe.

## Run it in Google Colab

Download [Africa Electricity Access.ipynb](Africa%20Electricity%20Access.ipynb) and open [Google Colab](https://colab.research.google.com/). Choose **File → Upload notebook**, select the file, then choose **Runtime → Run all**. No local Python installation, Git clone or API key is required.

The notebook generates `outputs/africa_electricity_access_2024.csv` and `outputs/africa_electricity_access_2024.html`.

## Data and method

The notebook retrieves World Bank World Development Indicators for [national electricity access](https://data.worldbank.org/indicator/EG.ELC.ACCS.ZS) and [total population](https://data.worldbank.org/indicator/SP.POP.TOTL). It joins the two series by country code for 2024, checks that each country appears once and validates that access rates are between 0% and 100%. Where either indicator is missing, the country is excluded from the ranking rather than assigned zero.

**Estimated population without access** = total population × (1 − national access rate ÷ 100).

The static chart uses separate World Bank [rural](https://data.worldbank.org/indicator/EG.ELC.ACCS.RU.ZS?locations=ZM) and [urban](https://data.worldbank.org/indicator/EG.ELC.ACCS.UR.ZS?locations=ZM) series for Zambia, cross-checked against the [DERCA Zambia snapshot](https://snapshot.derca.org/country/zambia). Each percentage uses its own population group as the denominator. The chart is a companion to the notebook, not one of its generated outputs.

## Limitations

Access rates do not measure reliability or affordability. Estimates derived from rounded rates are approximate. The analysis describes where access gaps are large; identifying suitable interventions would require more local data.


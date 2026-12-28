# COVID-19 Data Analysis and Visualization (2020–2022)

A complete, reproducible Python data analysis project exploring the global spread of COVID-19, regional and cross-country severity patterns, recovery trajectories, and the impact of government interventions across **12 countries in 6 inhabited regions** from **January 22, 2020 to December 31, 2022**.

Developed for **Red & White Skill Education — PR. Final Project (Option 1: COVID-19 Data Analysis and Visualization)**.

---

## Project Objectives

- Analyze COVID-19 trends in **confirmed cases, deaths, recoveries, and active cases** over time across countries and regions.
- Compare **absolute vs. population-normalized (per million)** impact and identify major pandemic waves and outliers.
- Visualize the **impact of government interventions** using the **Oxford OxCGRT Stringency Index** aligned with 14-day-forward case growth rates and initial lockdown onsets (`Stringency ≥ 70`).
- Deliver both **publication-quality static charts** (Matplotlib & Seaborn) and **interactive web dashboards** (Plotly), backed by a modular Python pipeline and an executed storytelling Jupyter notebook.

---

## Tools & Libraries

| Category | Technologies |
|---|---|
| **Data Manipulation** | `Pandas`, `NumPy` |
| **Static Visualization** | `Matplotlib`, `Seaborn` |
| **Interactive Visualization** | `Plotly` (standalone HTML dashboards) |
| **Notebook & Reporting** | `Jupyter Notebook` (`nbconvert`, `nbformat`) |
| **Data Sources** | Johns Hopkins University CSSE & Oxford OxCGRT |

---

## Project Structure

```text
covid19_final_project/
├── data/
│   ├── covid19_curated_dataset.csv          # Curated 12,900-row dataset (2020-01-22 to 2022-12-31)
│   └── data_dictionary.md                   # Column definitions, units, sources & quirks
├── notebooks/
│   └── covid19_analysis.ipynb               # Executed storytelling EDA & visualization notebook
├── outputs/
│   ├── charts/                              # 7 static Matplotlib/Seaborn PNG charts (200 DPI)
│   │   ├── 01_global_trends_cases_deaths_recoveries.png
│   │   ├── 02_regional_comparison_overview.png
│   │   ├── 03_country_daily_cases_7day_ma.png
│   │   ├── 04_cfr_and_recovery_rates.png
│   │   ├── 05_government_intervention_impact.png
│   │   ├── 06_stringency_vs_growth_correlation.png
│   │   └── 07_correlation_heatmap_and_outliers.png
│   ├── interactive/                         # 4 standalone interactive Plotly HTML dashboards
│   │   ├── 01_interactive_global_timeline.html
│   │   ├── 02_interactive_world_choropleth.html
│   │   ├── 03_interactive_intervention_impact.html
│   │   └── 04_interactive_country_comparison_dashboard.html
│   └── summary_metrics.csv                  # Country-level KPI summary table
├── src/
│   ├── __init__.py
│   ├── fetch_data.py                        # Downloads & merges JHU CSSE + OxCGRT datasets
│   ├── data_processing.py                   # Data audit, cleaning & feature engineering
│   ├── visualizations_static.py             # Matplotlib & Seaborn chart generators
│   └── visualizations_interactive.py        # Plotly interactive HTML dashboard generators
├── main.py                                  # End-to-end CLI pipeline runner
├── requirements.txt                         # Python package dependencies
└── README.md                                # Project documentation
```

---

## Dataset Sources & Attribution

- **COVID-19 Epidemiological Time Series:** [Johns Hopkins University CSSE COVID-19 Repository](https://github.com/CSSEGISandData/COVID-19) (`time_series_covid19_confirmed_global.csv`, `time_series_covid19_deaths_global.csv`, `time_series_covid19_recovered_global.csv`).
- **Government Policy Stringency Index:** [Oxford COVID-19 Government Response Tracker (OxCGRT)](https://github.com/OxCGRT/covid-policy-tracker) (`stringency_index_avg.csv`, 0–100 composite index).
- **Population Denominators:** UN World Population Prospects (2020 baseline estimates).
- **Detailed Schema & Quirks:** See [`data/data_dictionary.md`](data/data_dictionary.md).

**Coverage:** 12,900 rows × 9 raw columns — **12 countries** across **6 regions** (`2020-01-22` to `2022-12-31`, 1,075 days per country).

---

## Data Quality Audit & Assumptions

The raw dataset had **0 missing values**, yet real-world epidemiological reporting contains structural quirks that were explicitly audited and cleaned in [`src/data_processing.py`](src/data_processing.py):

| Audit Check | Count / Detail | Handling Strategy |
|---|---|---|
| **Discontinued / Invalid Recovery Rows** | `6,402` rows masked to `NaN` | JHU stopped global recovery tracking after **2021-08-04**. The **United States** stopped in December 2020 and the **United Kingdom** only reported `0.41%` of cumulative cases as recovered. Both countries are excluded from the verified recovery rate panel (`n = 10` continuously reporting countries). |
| **Negative Daily Case Revisions** | `17` occurrences | Flagged with `is_negative_revision = True` and clipped to `0` for smoothed rolling trends. |
| **Negative Daily Death Revisions** | `20` occurrences | Flagged with `is_negative_revision = True` and clipped to `0` for smoothed rolling trends. |
| **Stringency Index Imputation** | `0` cells needed imputation | Pipeline supports per-country forward-fill / backfill if gaps appear on refreshed pulls. |
| **Sub-National Aggregation** | Province/state rows summed | Combined into national totals (e.g., Australia, Canada, UK territories) **before** computing daily deltas. |
| **Population Baseline** | Fixed UN 2020 estimates | Applied consistently across 2020–2022 for per-million comparisons. |
| **Policy Lag Alignment** | `+14` days forward shift | Pairs day `t` government stringency with weekly case growth at day `t + 14` to account for incubation and testing delays. |
| **CFR & Growth Stabilization** | Minimum-volume thresholds | `cfr_pct` masked when `total_cases < 100`; `weekly_growth_rate_pct` masked when prior 7-day average `< 10` and clipped to `[-100%, 500%]`. |

---

## Key Findings (Verified as of 2022-12-31)

### Country-Level Summary

| Country | Region | Total Cases | Total Deaths | Cases / 1M | Deaths / 1M | CFR (%) | Peak Date (7d MA) | Max Stringency | Verified Recovery Rate (2021-08-04) |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| United States | North America | 100,765,333 | 1,092,764 | 304,424.5 | 3,301.4 | 1.08% | 2022-01-15 | 75.5 | Discontinued |
| India | Asia | 44,679,873 | 530,705 | 32,376.6 | 384.6 | 1.19% | 2021-05-08 | 100.0 | 97.37% |
| Germany | Europe | 37,369,866 | 161,465 | 446,026.6 | 1,927.2 | 0.43% | 2022-03-24 | 85.2 | 96.87% |
| Brazil | South America | 36,331,281 | 693,853 | 170,922.9 | 3,264.3 | 1.91% | 2022-01-29 | 81.0 | 88.70% |
| Japan | Asia | 29,234,677 | 57,274 | 231,147.2 | 452.8 | 0.20% | 2022-08-24 | 55.1 | 87.72% |
| South Korea | Asia | 29,116,800 | 32,219 | 567,920.1 | 628.4 | 0.11% | 2022-03-17 | 82.4 | 87.85% |
| Italy | Europe | 25,143,705 | 184,642 | 415,860.8 | 3,053.9 | 0.73% | 2022-01-14 | 93.5 | 94.84% |
| United Kingdom | Europe | 24,365,688 | 217,054 | 358,920.6 | 3,197.3 | 0.89% | 2022-02-01 | 88.0 | Discontinued |
| Australia | Oceania | 11,131,707 | 17,052 | 436,539.5 | 668.7 | 0.15% | 2022-01-13 | 78.2 | 68.39% |
| Canada | North America | 4,505,142 | 49,238 | 119,366.3 | 1,304.6 | 1.09% | 2022-01-10 | 76.4 | 97.72% |
| South Africa | Africa | 4,049,202 | 102,568 | 68,273.3 | 1,729.4 | 2.53% | 2021-12-17 | 88.0 | 90.93% |
| New Zealand | Oceania | 2,101,244 | 2,332 | 435,740.9 | 483.6 | 0.11% | 2022-03-06 | 96.3 | 98.02% |

### Regional Summary

| Region | Countries | Total Cases | Total Deaths | Cases / 1M | Deaths / 1M | CFR (%) | Avg. Stringency (2020) |
|---|---:|---:|---:|---:|---:|---:|---:|
| North America | 2 | 105,270,475 | 1,142,002 | 285,483.3 | 3,097.0 | 1.08% | 59.9 |
| Asia | 3 | 103,031,350 | 620,198 | 66,141.1 | 398.1 | 0.60% | 51.8 |
| Europe | 3 | 86,879,259 | 563,161 | 409,553.2 | 2,654.8 | 0.65% | 61.3 |
| South America | 1 | 36,331,281 | 693,853 | 170,922.9 | 3,264.3 | 1.91% | 60.9 |
| Oceania | 2 | 13,232,951 | 19,384 | 436,412.5 | 639.3 | 0.15% | 49.0 |
| Africa | 1 | 4,049,202 | 102,568 | 68,273.3 | 1,729.4 | 2.53% | 57.8 |

### Government Intervention Impact (14-Day-Forward Growth by Stringency Tier)

| Stringency Tier (Day `t`) | Observations | Mean Growth at `t+14` (%) | Median Growth at `t+14` (%) | IQR (Q25 to Q75) |
|---|---:|---:|---:|---|
| Low (`<30`) | 2,572 | +20.14% | +0.62% | -18.08% to +22.65% |
| Moderate (`30–60`) | 4,787 | +15.63% | +1.95% | -15.68% to +25.96% |
| High (`60–80`) | 3,568 | +4.20% | -1.34% | -17.28% to +17.31% |
| Very High (`80+`) | 764 | +7.31% | +2.21% | -18.71% to +27.16% |

**Headline Insights:**
1. **Omicron drove peak confirmed cases globally:** 10 of 12 countries recorded their highest 7-day rolling daily case average between December 2021 and March 2022 (India peaked during Delta in May 2021; Japan peaked in August 2022).
2. **Population normalization flips the leaderboard:** While the **United States (100.8M)**, **India (44.7M)**, and **Germany (37.4M)** led absolute cumulative cases, **South Korea (567,920/1M)**, **Germany (446,027/1M)**, **Australia (436,540/1M)**, and **New Zealand (435,741/1M)** had the highest cases per million.
3. **Mortality diverged sharply from infection rate:** **South Africa (2.53%)** and **Brazil (1.91%)** recorded the highest CFRs, while **South Korea (0.11%)**, **New Zealand (0.11%)**, **Australia (0.15%)**, and **Japan (0.20%)** maintained the lowest CFRs.
4. **High stringency preceded sharply lower average growth:** Days under **High stringency (60–80)** averaged **+4.20%** weekly case growth 14 days later versus **+20.14%** under **Low stringency (`<30`)**. (Higher means under **Very High (`80+`)** largely reflect reactive lockdowns enacted during already-explosive early waves.)

---

## Visual Gallery

### 1. Global Pandemic Trajectory: Cases, Deaths & Recoveries
![Global COVID-19 Trends](outputs/charts/01_global_trends_cases_deaths_recoveries.png)

### 2. Regional Comparison: Absolute vs. Per-Million Burden
![Regional Comparison](outputs/charts/02_regional_comparison_overview.png)

### 3. Country-Level Daily New Cases per Million (7-Day Moving Average)
![Country Daily Cases Small Multiples](outputs/charts/03_country_daily_cases_7day_ma.png)

### 4. Case Fatality Rate (CFR) & Verified Recovery Rates
![CFR and Recovery Rates](outputs/charts/04_cfr_and_recovery_rates.png)

### 5. Government Interventions (Oxford Stringency Index) vs. Case Waves
![Government Intervention Impact](outputs/charts/05_government_intervention_impact.png)

### 6. Policy Effectiveness: Stringency Tiers & Pre/Post Lockdown Growth
![Stringency vs Growth Correlation](outputs/charts/06_stringency_vs_growth_correlation.png)

### 7. Feature Correlations & Country-Level Outlier Detection
![Correlation Heatmap and Outliers](outputs/charts/07_correlation_heatmap_and_outliers.png)

---

## Interactive Dashboards (Plotly HTML)

Open any of these standalone HTML files directly in a web browser for zooming, hovering, country filtering, and metric toggles:

| Dashboard | Interactive Features |
|---|---|
| [`01_interactive_global_timeline.html`](outputs/interactive/01_interactive_global_timeline.html) | Multi-country timeline with dropdown switcher (Cases, Cases/1M, Deaths, Stringency) & range slider |
| [`02_interactive_world_choropleth.html`](outputs/interactive/02_interactive_world_choropleth.html) | World choropleth map of Cases per Million with rich country hover tooltips |
| [`03_interactive_intervention_impact.html`](outputs/interactive/03_interactive_intervention_impact.html) | Dual-axis Stringency vs. Cases/1M explorer with dropdown selector for all 12 countries |
| [`04_interactive_country_comparison_dashboard.html`](outputs/interactive/04_interactive_country_comparison_dashboard.html) | Monthly animated bubble chart (Stringency vs. Cases/1M, bubble size = Total Deaths, colored by Region) |

---

## How to Run Locally

### 1. Clone / Open the Project Directory

```bash
cd covid19_final_project
```

### 2. Create a Virtual Environment & Install Dependencies

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Run the Full Pipeline

Using the included curated dataset (works offline):

```bash
python main.py
```

Optional flags:

```bash
python main.py --refresh-data       # Re-download JHU CSSE & OxCGRT data from GitHub first
python main.py --skip-interactive   # Generate only static PNG charts & summary CSV
```

### 4. Explore the Executed Jupyter Notebook

```bash
jupyter notebook notebooks/covid19_analysis.ipynb
```

All outputs, summary tables, Matplotlib/Seaborn charts, and Plotly previews are already pre-rendered inside [`notebooks/covid19_analysis.ipynb`](notebooks/covid19_analysis.ipynb).

---

## Limitations & Future Scope

- **Observational Analysis:** Correlations between OxCGRT stringency and case growth show statistical *association*, not isolated causal proof; confounding factors such as vaccination rates, variant transmissibility, testing policies, and voluntary behavioral changes are not controlled for.
- **Reporting Heterogeneity:** Differences in national testing volume, asymptomatic screening, and death-attribution standards affect cross-country case counts and CFR comparisons.
- **Future Improvements:** Incorporate vaccination coverage (Our World in Data), excess mortality data, age-standardized fatality rates, and time-series forecasting models (e.g., SARIMA/Prophet).

---

## Author

- **GitHub:** [@kunj848](https://github.com/kunj848)
- **Coursework:** Red & White Skill Education — Python Final Project

# Data Dictionary — COVID-19 Curated Dataset

This document describes the raw columns stored in `data/covid19_curated_dataset.csv`, the engineered features created in `src/data_processing.py`, official data sources, and known dataset quirks.

---

## 1. Data Sources

| Source | Dataset / File | Coverage & Attribution |
|---|---|---|
| **Johns Hopkins University CSSE** | `time_series_covid19_confirmed_global.csv`, `time_series_covid19_deaths_global.csv`, `time_series_covid19_recovered_global.csv` | Daily cumulative national counts aggregated from province/state rows ([CSSEGISandData/COVID-19](https://github.com/CSSEGISandData/COVID-19)). |
| **Oxford COVID-19 Government Response Tracker (OxCGRT)** | `stringency_index_avg.csv` | Daily composite government policy strictness index (0–100 scale) ([OxCGRT/covid-policy-dataset](https://github.com/OxCGRT/covid-policy-dataset)). |
| **UN World Population Prospects (2020)** | Hardcoded reference metadata in `src/fetch_data.py` | Used as a consistent denominator for per-million normalization across all 12 countries. |

### Selected Countries (12 Countries, 6 Regions)

| Region | Countries (ISO-3) |
|---|---|
| **Asia** | India (`IND`), Japan (`JPN`), South Korea (`KOR`) |
| **Europe** | United Kingdom (`GBR`), Germany (`DEU`), Italy (`ITA`) |
| **North America** | United States (`USA`), Canada (`CAN`) |
| **South America** | Brazil (`BRA`) |
| **Africa** | South Africa (`ZAF`) |
| **Oceania** | Australia (`AUS`), New Zealand (`NZL`) |

**Date Range:** `2020-01-22` to `2022-12-31`

---

## 2. Raw Columns (`data/covid19_curated_dataset.csv`)

| Column | Type | Unit | Description |
|---|---|---|---|
| `date` | `string` (`YYYY-MM-DD`) | Date | Observation date. |
| `country` | `string` | Name | Standardized English country name. |
| `iso_code` | `string` | ISO-3 | Three-letter country code used for joining OxCGRT data and Plotly choropleth maps. |
| `region` | `string` | Region | Continental/geographical region grouping (6 regions). |
| `population` | `int64` | People | Fixed UN 2020 baseline population. |
| `total_cases` | `float64` / `int64` | Count | Cumulative confirmed COVID-19 cases reported by JHU CSSE. |
| `total_deaths` | `float64` / `int64` | Count | Cumulative confirmed COVID-19 deaths reported by JHU CSSE. |
| `total_recovered` | `float64` / `int64` | Count | Cumulative recovered COVID-19 cases reported by JHU CSSE (valid through `2021-08-04`; see quirks below). |
| `stringency_index` | `float64` | Index (0–100) | OxCGRT composite policy strictness score (`0` = no restrictions, `100` = strictest lockdown). |

---

## 3. Engineered Columns (`src/data_processing.py`)

| Column | Type | Unit | Formula / Definition |
|---|---|---|---|
| `new_cases` | `float64` | Count/day | Daily difference of `total_cases` per country, clipped at `0` after flagging negative revisions. |
| `new_deaths` | `float64` | Count/day | Daily difference of `total_deaths` per country, clipped at `0` after flagging negative revisions. |
| `new_recovered` | `float64` | Count/day | Daily difference of valid `total_recovered` per country, clipped at `0`. |
| `is_negative_revision` | `bool` | Flag | `True` if raw daily delta for cases or deaths was negative (retrospective reporting correction). |
| `cases_7d_ma` | `float64` | Count/day | 7-day rolling mean of `new_cases` per country (`min_periods=1`). |
| `deaths_7d_ma` | `float64` | Count/day | 7-day rolling mean of `new_deaths` per country (`min_periods=1`). |
| `cases_per_million` | `float64` | Per 1M | `(total_cases / population) * 1,000,000`. |
| `deaths_per_million` | `float64` | Per 1M | `(total_deaths / population) * 1,000,000`. |
| `new_cases_per_million_7d` | `float64` | Per 1M/day | `(cases_7d_ma / population) * 1,000,000`. |
| `cfr_pct` | `float64` | % | Case Fatality Rate: `(total_deaths / total_cases) * 100` (set to `NaN` when `total_cases < 100`). |
| `recovery_rate_pct` | `float64` | % | `(total_recovered / total_cases) * 100` (only when `total_recovered` is valid and `total_cases >= 100`). |
| `active_cases` | `float64` | Count | `max(total_cases - total_deaths - total_recovered, 0)` (only when `total_recovered` is valid). |
| `weekly_growth_rate_pct` | `float64` | % | 7-day percentage change of `cases_7d_ma` (masked when `cases_7d_ma < 10`, clipped to `[-100, 500]`). |
| `growth_rate_lag14_pct` | `float64` | % | `weekly_growth_rate_pct` shifted forward by `-14` days per country to align a day's policy stringency with case growth two weeks later. |
| `stringency_tier` | `category` | Tier | Binned `stringency_index`: `Low (<30)`, `Moderate (30–60)`, `High (60–80)`, `Very High (80+)`. |

---

## 4. Known Dataset Quirks & Limitations

1. **JHU Recovery Tracking Discontinued (`2021-08-05` onward):** Johns Hopkins University stopped updating global recovered counts after `2021-08-04`, causing values to drop to `0`. Some countries (such as the United States in December 2020) stopped reporting recoveries even earlier. These invalidated entries are converted to `NaN` in `src/data_processing.py` so recovery rates and active cases are never misleadingly plotted as zero.
2. **Retrospective Reporting Revisions:** Health authorities occasionally corrected historical case or death totals downward, producing negative daily differences. These are audited, flagged via `is_negative_revision`, and clipped to `0` for smoothed trend visualizations.
3. **Sub-National Aggregation:** JHU separates territories and provinces (e.g., Australia, Canada, United Kingdom). Rows are summed by `Country/Region` prior to calculating daily differences and per-million metrics.
4. **Fixed Population Denominator:** Per-million rates use UN 2020 population estimates across all three years.
5. **Stringency Index Coverage:** Missing `stringency_index` values inside a country's timeline are forward-filled (reflecting that policies stay active until updated), with leading pre-policy gaps backfilled only if present.

"""Data cleaning, quality auditing, and feature engineering for COVID-19 analysis."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd

RECOVERY_CUTOFF_DATE = pd.Timestamp("2021-08-04")
STRINGENCY_BINS = [-0.01, 30, 60, 80, 100.01]
STRINGENCY_LABELS = ["Low (<30)", "Moderate (30-60)", "High (60-80)", "Very High (80+)"]


def load_raw_data(csv_path: str | Path) -> pd.DataFrame:
    """Load the curated COVID-19 CSV, parse dates, and sort chronologically by country."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. Run `python src/fetch_data.py` or `python main.py --refresh-data` first."
        )
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["country", "date"]).reset_index(drop=True)
    return df


def clean_and_engineer_features(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Audit data quality, clean anomalies, and engineer epidemiological features.

    Returns:
        Tuple of (processed_df, audit_report).
    """
    out = df.copy().sort_values(["country", "date"]).reset_index(drop=True)

    # 1. Raw missing value audit BEFORE any cleaning/imputation
    raw_missing = {col: int(cnt) for col, cnt in out.isna().sum().items()}
    audit_report: Dict[str, Any] = {
        "raw_rows": int(len(out)),
        "raw_columns": int(out.shape[1]),
        "date_min": out["date"].min().strftime("%Y-%m-%d"),
        "date_max": out["date"].max().strftime("%Y-%m-%d"),
        "countries": int(out["country"].nunique()),
        "regions": int(out["region"].nunique()),
        "raw_missing": raw_missing,
    }

    # 2. Recovery discontinuation handling (JHU stopped global tracking after 2021-08-04,
    #    and some countries stopped/reset to 0 earlier, e.g., US after 2020-12-13).
    out["total_recovered"] = pd.to_numeric(out["total_recovered"], errors="coerce")
    cum_max_rec = out.groupby("country")["total_recovered"].cummax()
    invalid_recovery_mask = (out["date"] > RECOVERY_CUTOFF_DATE) | (
        (out["total_recovered"].fillna(0) == 0) & (cum_max_rec.fillna(0) > 0)
    )
    # Also mark countries that reported zero recoveries throughout when clearly unrecorded (e.g., UK quirks handled below).
    audit_report["invalid_recovered_rows_masked"] = int(invalid_recovery_mask.sum())
    out.loc[invalid_recovery_mask, "total_recovered"] = np.nan

    # 3. Stringency index imputation (forward-fill active policy, backfill leading gaps)
    stringency_missing_before = int(out["stringency_index"].isna().sum())
    out["stringency_index"] = (
        out.groupby("country")["stringency_index"]
        .transform(lambda s: s.ffill().bfill())
    )
    stringency_missing_after = int(out["stringency_index"].isna().sum())
    audit_report["stringency_imputed"] = stringency_missing_before - stringency_missing_after
    audit_report["stringency_remaining_missing"] = stringency_missing_after

    # 4. Daily deltas & negative revision detection
    raw_new_cases = out.groupby("country")["total_cases"].diff()
    raw_new_deaths = out.groupby("country")["total_deaths"].diff()
    raw_new_recovered = out.groupby("country")["total_recovered"].diff()

    # For the very first date per country, use cumulative total as day-0 count (clipped >= 0)
    raw_new_cases = raw_new_cases.fillna(out["total_cases"])
    raw_new_deaths = raw_new_deaths.fillna(out["total_deaths"])

    neg_cases_cnt = int((raw_new_cases < 0).sum())
    neg_deaths_cnt = int((raw_new_deaths < 0).sum())
    out["is_negative_revision"] = (raw_new_cases < 0) | (raw_new_deaths < 0)

    audit_report["negative_case_revisions"] = neg_cases_cnt
    audit_report["negative_death_revisions"] = neg_deaths_cnt
    audit_report["total_negative_revision_rows"] = int(out["is_negative_revision"].sum())

    out["new_cases"] = raw_new_cases.clip(lower=0)
    out["new_deaths"] = raw_new_deaths.clip(lower=0)
    out["new_recovered"] = raw_new_recovered.clip(lower=0)

    # 5. Smoothed rolling averages (7-day moving average)
    out["cases_7d_ma"] = (
        out.groupby("country")["new_cases"]
        .transform(lambda s: s.rolling(window=7, min_periods=1).mean())
    )
    out["deaths_7d_ma"] = (
        out.groupby("country")["new_deaths"]
        .transform(lambda s: s.rolling(window=7, min_periods=1).mean())
    )

    # 6. Population-normalized metrics (per million)
    out["cases_per_million"] = (out["total_cases"] / out["population"]) * 1_000_000
    out["deaths_per_million"] = (out["total_deaths"] / out["population"]) * 1_000_000
    out["new_cases_per_million_7d"] = (out["cases_7d_ma"] / out["population"]) * 1_000_000

    # 7. Epidemiological ratios (guarded against zero/early-outbreak noise)
    out["cfr_pct"] = np.where(
        out["total_cases"] >= 100,
        (out["total_deaths"] / out["total_cases"]) * 100.0,
        np.nan,
    )
    valid_rec = out["total_recovered"].notna() & (out["total_cases"] >= 100)
    out["recovery_rate_pct"] = np.where(
        valid_rec,
        np.clip((out["total_recovered"] / out["total_cases"]) * 100.0, 0, 100),
        np.nan,
    )
    out["active_cases"] = np.where(
        out["total_recovered"].notna(),
        np.maximum(out["total_cases"] - out["total_deaths"] - out["total_recovered"], 0),
        np.nan,
    )

    # 8. Weekly growth rate of 7-day average cases & 14-day forward-shifted growth
    prev_7d = out.groupby("country")["cases_7d_ma"].shift(7)
    weekly_growth = np.where(
        (prev_7d >= 10) & (out["cases_7d_ma"].notna()),
        ((out["cases_7d_ma"] - prev_7d) / prev_7d) * 100.0,
        np.nan,
    )
    out["weekly_growth_rate_pct"] = pd.Series(weekly_growth, index=out.index).clip(-100, 500)

    # Shift -14 days within each country: associates day t's stringency with growth at day t+14
    out["growth_rate_lag14_pct"] = out.groupby("country")["weekly_growth_rate_pct"].shift(-14)

    # 9. Stringency tier categories
    out["stringency_tier"] = pd.cut(
        out["stringency_index"],
        bins=STRINGENCY_BINS,
        labels=STRINGENCY_LABELS,
    )

    return out, audit_report


def compute_summary_tables(df: pd.DataFrame) -> Dict[str, pd.DataFrame]:
    """Compute country-level, region-level, and government intervention summary tables."""
    # Country-level summary
    country_rows = []
    for country, grp in df.groupby("country"):
        grp = grp.sort_values("date")
        latest = grp.iloc[-1]
        peak_idx = grp["cases_7d_ma"].idxmax()
        peak_row = grp.loc[peak_idx]
        grp_2020 = grp[grp["date"].dt.year == 2020]

        # Last valid recovery rate for this country (require continuous reporting through Jul 2021 & >= 10%)
        valid_rec_grp = grp[grp["recovery_rate_pct"].notna()]
        if not valid_rec_grp.empty and valid_rec_grp["total_recovered"].max() > 0:
            last_rec = valid_rec_grp.iloc[-1]
            candidate_rate = float(last_rec["recovery_rate_pct"])
            if last_rec["date"] >= pd.Timestamp("2021-07-01") and candidate_rate >= 10.0:
                verified_rec_rate = candidate_rate
                last_rec_date = last_rec["date"].strftime("%Y-%m-%d")
            else:
                verified_rec_rate = np.nan
                last_rec_date = "Discontinued"
        else:
            verified_rec_rate = np.nan
            last_rec_date = "N/A"

        country_rows.append(
            {
                "country": country,
                "iso_code": latest["iso_code"],
                "region": latest["region"],
                "population": int(latest["population"]),
                "total_cases": int(latest["total_cases"]),
                "total_deaths": int(latest["total_deaths"]),
                "cases_per_million": round(float(latest["cases_per_million"]), 1),
                "deaths_per_million": round(float(latest["deaths_per_million"]), 1),
                "final_cfr_pct": round(float(latest["cfr_pct"]), 2) if pd.notna(latest["cfr_pct"]) else np.nan,
                "peak_daily_cases_7d": round(float(peak_row["cases_7d_ma"]), 1),
                "peak_cases_per_million_7d": round(float(peak_row["new_cases_per_million_7d"]), 1),
                "peak_date": peak_row["date"].strftime("%Y-%m-%d"),
                "max_stringency": round(float(grp["stringency_index"].max()), 1),
                "avg_stringency_2020": round(float(grp_2020["stringency_index"].mean()), 1),
                "avg_stringency_all": round(float(grp["stringency_index"].mean()), 1),
                "verified_recovery_rate_pct": round(verified_rec_rate, 2) if pd.notna(verified_rec_rate) else np.nan,
                "last_recovery_date": last_rec_date,
            }
        )

    country_summary = (
        pd.DataFrame(country_rows)
        .sort_values("total_cases", ascending=False)
        .reset_index(drop=True)
    )

    # Region-level summary
    region_summary = (
        country_summary.groupby("region", as_index=False)
        .agg(
            countries=("country", "count"),
            population=("population", "sum"),
            total_cases=("total_cases", "sum"),
            total_deaths=("total_deaths", "sum"),
            avg_stringency_2020=("avg_stringency_2020", "mean"),
        )
    )
    region_summary["cases_per_million"] = (
        region_summary["total_cases"] / region_summary["population"]
    ) * 1_000_000
    region_summary["deaths_per_million"] = (
        region_summary["total_deaths"] / region_summary["population"]
    ) * 1_000_000
    region_summary["cfr_pct"] = (
        region_summary["total_deaths"] / region_summary["total_cases"]
    ) * 100.0
    region_summary = region_summary.sort_values("total_cases", ascending=False).reset_index(drop=True)

    # Intervention tier summary (stringency on day t vs case growth 14 days later)
    tier_summary = (
        df.dropna(subset=["stringency_tier", "growth_rate_lag14_pct"])
        .groupby("stringency_tier", observed=True, as_index=False)
        .agg(
            observations=("growth_rate_lag14_pct", "count"),
            mean_growth_lag14_pct=("growth_rate_lag14_pct", "mean"),
            median_growth_lag14_pct=("growth_rate_lag14_pct", "median"),
            q25_growth_lag14_pct=("growth_rate_lag14_pct", lambda s: s.quantile(0.25)),
            q75_growth_lag14_pct=("growth_rate_lag14_pct", lambda s: s.quantile(0.75)),
        )
    )

    # Lockdown onset before/after comparison (first date stringency_index >= 70)
    lockdown_rows = []
    for country, grp in df.groupby("country"):
        grp = grp.sort_values("date").reset_index(drop=True)
        high_days = grp[grp["stringency_index"] >= 70]
        if high_days.empty:
            continue
        onset_date = high_days.iloc[0]["date"]
        pre_window = grp[(grp["date"] >= onset_date - pd.Timedelta(days=6)) & (grp["date"] <= onset_date)]
        post_window = grp[
            (grp["date"] >= onset_date + pd.Timedelta(days=15))
            & (grp["date"] <= onset_date + pd.Timedelta(days=21))
        ]
        pre_growth = pre_window["weekly_growth_rate_pct"].mean()
        post_growth = post_window["weekly_growth_rate_pct"].mean()
        if pd.notna(pre_growth) and pd.notna(post_growth):
            lockdown_rows.append(
                {
                    "country": country,
                    "region": grp.iloc[0]["region"],
                    "lockdown_onset_date": onset_date.strftime("%Y-%m-%d"),
                    "onset_stringency": round(float(high_days.iloc[0]["stringency_index"]), 1),
                    "pre_lockdown_growth_pct": round(float(pre_growth), 1),
                    "post_21d_growth_pct": round(float(post_growth), 1),
                    "growth_change_pp": round(float(post_growth - pre_growth), 1),
                }
            )
    lockdown_comparison = pd.DataFrame(lockdown_rows)
    if not lockdown_comparison.empty:
        lockdown_comparison = lockdown_comparison.sort_values("growth_change_pp").reset_index(drop=True)

    return {
        "country_summary": country_summary,
        "region_summary": region_summary,
        "tier_summary": tier_summary,
        "lockdown_comparison": lockdown_comparison,
    }

"""Fetch and curate real COVID-19 datasets from Johns Hopkins CSSE and Oxford OxCGRT.

Outputs a unified, long-format CSV at:
    data/covid19_curated_dataset.csv

Columns:
    date, country, iso_code, region, population,
    total_cases, total_deaths, total_recovered, stringency_index
"""

from __future__ import annotations

import io
from pathlib import Path
from typing import Dict, List
import urllib.error
import urllib.request

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_CSV = DATA_DIR / "covid19_curated_dataset.csv"

START_DATE = "2020-01-22"
END_DATE = "2022-12-31"

JHU_BASE = (
    "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/"
    "csse_covid_19_data/csse_covid_19_time_series"
)
JHU_URLS = {
    "total_cases": f"{JHU_BASE}/time_series_covid19_confirmed_global.csv",
    "total_deaths": f"{JHU_BASE}/time_series_covid19_deaths_global.csv",
    "total_recovered": f"{JHU_BASE}/time_series_covid19_recovered_global.csv",
}

OXCGRT_URLS = [
    "https://raw.githubusercontent.com/OxCGRT/covid-policy-dataset/main/data/timeseries/stringency_index_avg.csv",
    "https://raw.githubusercontent.com/OxCGRT/covid-policy-tracker/master/data/timeseries/stringency_index_avg.csv",
]

# 12 representative countries across all 6 inhabited regions (UN 2020 populations).
COUNTRIES_META: List[Dict[str, object]] = [
    {"country": "India", "jhu_name": "India", "iso_code": "IND", "region": "Asia", "population": 1380004385},
    {"country": "Japan", "jhu_name": "Japan", "iso_code": "JPN", "region": "Asia", "population": 126476461},
    {"country": "South Korea", "jhu_name": "Korea, South", "iso_code": "KOR", "region": "Asia", "population": 51269185},
    {"country": "United Kingdom", "jhu_name": "United Kingdom", "iso_code": "GBR", "region": "Europe", "population": 67886011},
    {"country": "Germany", "jhu_name": "Germany", "iso_code": "DEU", "region": "Europe", "population": 83783942},
    {"country": "Italy", "jhu_name": "Italy", "iso_code": "ITA", "region": "Europe", "population": 60461826},
    {"country": "United States", "jhu_name": "US", "iso_code": "USA", "region": "North America", "population": 331002651},
    {"country": "Canada", "jhu_name": "Canada", "iso_code": "CAN", "region": "North America", "population": 37742154},
    {"country": "Brazil", "jhu_name": "Brazil", "iso_code": "BRA", "region": "South America", "population": 212559417},
    {"country": "South Africa", "jhu_name": "South Africa", "iso_code": "ZAF", "region": "Africa", "population": 59308690},
    {"country": "Australia", "jhu_name": "Australia", "iso_code": "AUS", "region": "Oceania", "population": 25499884},
    {"country": "New Zealand", "jhu_name": "New Zealand", "iso_code": "NZL", "region": "Oceania", "population": 4822233},
]


def _download_csv(url: str, timeout: int = 45) -> pd.DataFrame:
    """Download a CSV from a public HTTPS URL into a DataFrame."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (COVID-19 Data Analysis Project)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw_bytes = resp.read()
    return pd.read_csv(io.BytesIO(raw_bytes), low_memory=False)


def _process_jhu_metric(url: str, metric_col: str, jhu_to_iso: Dict[str, str]) -> pd.DataFrame:
    """Load, aggregate provinces/states, filter countries, and melt a JHU time-series CSV."""
    print(f"Downloading JHU {metric_col}...")
    df = _download_csv(url)

    non_date_cols = {"Province/State", "Country/Region", "Lat", "Long"}
    date_cols = [c for c in df.columns if c not in non_date_cols]

    # Aggregate sub-national rows (e.g., Australia, Canada, UK territories) BEFORE melting.
    df = df[df["Country/Region"].isin(jhu_to_iso.keys())].copy()
    agg_df = df.groupby("Country/Region", as_index=False)[date_cols].sum(numeric_only=True)

    melted = agg_df.melt(
        id_vars=["Country/Region"],
        value_vars=date_cols,
        var_name="date",
        value_name=metric_col,
    )
    melted["iso_code"] = melted["Country/Region"].map(jhu_to_iso)
    melted["date"] = pd.to_datetime(melted["date"], format="%m/%d/%y", errors="coerce")
    melted = melted.dropna(subset=["date"])
    melted = melted[(melted["date"] >= START_DATE) & (melted["date"] <= END_DATE)]
    melted[metric_col] = pd.to_numeric(melted[metric_col], errors="coerce")

    return melted[["date", "iso_code", metric_col]]


def _process_oxcgrt_stringency(iso_codes: List[str]) -> pd.DataFrame:
    """Download and parse Oxford OxCGRT Stringency Index time-series by ISO-3 code."""
    df = None
    last_error = None
    for url in OXCGRT_URLS:
        try:
            print(f"Downloading OxCGRT stringency index from: {url}")
            df = _download_csv(url)
            break
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            last_error = exc
            print(f"  Warning: failed to download from {url} ({exc}). Trying fallback...")

    if df is None:
        raise RuntimeError(f"Could not download OxCGRT stringency index: {last_error}")

    # Detect country code column dynamically (different repo revisions use snake_case or CamelCase).
    cols_lower = {c.lower(): c for c in df.columns}
    code_col = cols_lower.get("country_code") or cols_lower.get("countrycode")
    if code_col is None:
        raise KeyError(f"Could not find country code column in OxCGRT columns: {list(df.columns[:12])}")

    # Prefer national-level rows if jurisdiction column is present.
    juris_col = cols_lower.get("jurisdiction")
    if juris_col is not None:
        nat_mask = df[juris_col].astype(str).str.upper().str.contains("NAT_TOTAL", na=False)
        if nat_mask.any():
            df = df[nat_mask].copy()

    # Keep only rows without a region_code if present (country-level rows).
    region_code_col = cols_lower.get("region_code") or cols_lower.get("regioncode")
    if region_code_col is not None and df[region_code_col].isna().any():
        df = df[df[region_code_col].isna()].copy()

    df = df[df[code_col].astype(str).str.upper().isin(iso_codes)].copy()
    df["iso_code"] = df[code_col].astype(str).str.upper()

    # Identify date columns flexibly (e.g., '01Jan2020', '2020-01-01', etc.).
    date_col_map: Dict[str, pd.Timestamp] = {}
    for col in df.columns:
        if col in {code_col, "iso_code", juris_col, region_code_col}:
            continue
        parsed = pd.to_datetime(str(col), errors="coerce")
        if pd.notna(parsed) and pd.Timestamp("2019-12-01") <= parsed <= pd.Timestamp("2024-01-01"):
            date_col_map[col] = parsed

    if not date_col_map:
        raise ValueError("No valid date columns detected in OxCGRT stringency index dataset.")

    # Deduplicate by iso_code in case multiple rows exist per country (take mean).
    date_cols = list(date_col_map.keys())
    for c in date_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    grouped = df.groupby("iso_code", as_index=False)[date_cols].mean(numeric_only=True)

    melted = grouped.melt(
        id_vars=["iso_code"],
        value_vars=date_cols,
        var_name="date_raw",
        value_name="stringency_index",
    )
    melted["date"] = melted["date_raw"].map(date_col_map)
    melted = melted[(melted["date"] >= START_DATE) & (melted["date"] <= END_DATE)]
    return melted[["date", "iso_code", "stringency_index"]]


def fetch_and_save_dataset(output_path: Path = OUTPUT_CSV) -> pd.DataFrame:
    """Download, merge, validate, and save the curated COVID-19 dataset."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    meta_df = pd.DataFrame(COUNTRIES_META)
    jhu_to_iso = dict(zip(meta_df["jhu_name"], meta_df["iso_code"]))
    iso_codes = meta_df["iso_code"].tolist()

    # Fetch and merge JHU metrics
    merged: pd.DataFrame | None = None
    for metric_col, url in JHU_URLS.items():
        part = _process_jhu_metric(url, metric_col, jhu_to_iso)
        if merged is None:
            merged = part
        else:
            merged = merged.merge(part, on=["date", "iso_code"], how="outer")

    assert merged is not None

    # Fetch and merge Oxford Stringency Index
    stringency_df = _process_oxcgrt_stringency(iso_codes)
    merged = merged.merge(stringency_df, on=["date", "iso_code"], how="left")

    # Attach country metadata
    merged = merged.merge(
        meta_df[["country", "iso_code", "region", "population"]],
        on="iso_code",
        how="left",
    )

    ordered_cols = [
        "date",
        "country",
        "iso_code",
        "region",
        "population",
        "total_cases",
        "total_deaths",
        "total_recovered",
        "stringency_index",
    ]
    merged = merged[ordered_cols].sort_values(["country", "date"]).reset_index(drop=True)
    merged["date"] = merged["date"].dt.strftime("%Y-%m-%d")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(output_path, index=False)

    print(f"\nSaved curated dataset to: {output_path}")
    print(f"Shape: {merged.shape[0]:,} rows x {merged.shape[1]} columns")
    print(f"Countries ({merged['country'].nunique()}): {', '.join(sorted(merged['country'].unique()))}")
    print(f"Date range: {merged['date'].min()} to {merged['date'].max()}")
    print("Missing values per column:")
    print(merged.isna().sum().to_string())
    return merged


if __name__ == "__main__":
    fetch_and_save_dataset()

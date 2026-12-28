"""Main CLI entry point for the COVID-19 Data Analysis and Visualization project.

Usage:
    python main.py                  # Run cleaning, console report, static & interactive charts
    python main.py --refresh-data   # Re-download raw JHU CSSE & OxCGRT data first
    python main.py --skip-interactive  # Skip generating Plotly HTML files
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

# Ensure project root is importable regardless of working directory
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_processing import clean_and_engineer_features, compute_summary_tables, load_raw_data
from src.fetch_data import OUTPUT_CSV, fetch_and_save_dataset
from src.visualizations_interactive import generate_all_interactive_charts
from src.visualizations_static import generate_all_static_charts

OUTPUTS_DIR = PROJECT_ROOT / "outputs"
CHARTS_DIR = OUTPUTS_DIR / "charts"
INTERACTIVE_DIR = OUTPUTS_DIR / "interactive"
SUMMARY_CSV = OUTPUTS_DIR / "summary_metrics.csv"


def _print_banner(title: str) -> None:
    print("\n" + "=" * 78)
    print(f" {title}")
    print("=" * 78)


def main() -> int:
    parser = argparse.ArgumentParser(description="COVID-19 Data Analysis and Visualization Pipeline")
    parser.add_argument(
        "--refresh-data",
        action="store_true",
        help="Download fresh data from JHU CSSE and Oxford OxCGRT before running analysis.",
    )
    parser.add_argument(
        "--skip-interactive",
        action="store_true",
        help="Skip generating interactive Plotly HTML dashboards.",
    )
    args = parser.parse_args()

    _print_banner("COVID-19 DATA ANALYSIS & VISUALIZATION PROJECT")

    if args.refresh_data:
        print("Refreshing raw dataset from official sources...")
        fetch_and_save_dataset(OUTPUT_CSV)

    raw_df = load_raw_data(OUTPUT_CSV)
    processed_df, audit = clean_and_engineer_features(raw_df)
    summary_tables = compute_summary_tables(processed_df)

    # Console summary report
    print(f"Dataset shape     : {audit['raw_rows']:,} rows x {audit['raw_columns']} raw columns")
    print(f"Coverage period   : {audit['date_min']} to {audit['date_max']}")
    print(f"Geographic scope  : {audit['countries']} countries across {audit['regions']} regions")

    _print_banner("DATA QUALITY AUDIT")
    print("Raw missing values:")
    for col, cnt in audit["raw_missing"].items():
        print(f"  - {col:20s}: {cnt:,}")
    print(f"Discontinued/invalid recovery rows masked (NaN) : {audit['invalid_recovered_rows_masked']:,}")
    print(f"Stringency missing cells imputed (ffill/bfill)  : {audit['stringency_imputed']:,}")
    print(f"Negative daily case revisions flagged & clipped : {audit['negative_case_revisions']:,}")
    print(f"Negative daily death revisions flagged & clipped: {audit['negative_death_revisions']:,}")

    _print_banner("COUNTRY SUMMARY (AS OF 2022-12-31)")
    cs = summary_tables["country_summary"][
        [
            "country",
            "region",
            "total_cases",
            "total_deaths",
            "cases_per_million",
            "deaths_per_million",
            "final_cfr_pct",
            "max_stringency",
        ]
    ]
    print(cs.to_string(index=False))

    _print_banner("REGIONAL SUMMARY")
    rs = summary_tables["region_summary"][
        [
            "region",
            "countries",
            "total_cases",
            "total_deaths",
            "cases_per_million",
            "deaths_per_million",
            "cfr_pct",
            "avg_stringency_2020",
        ]
    ].copy()
    rs["cases_per_million"] = rs["cases_per_million"].round(1)
    rs["deaths_per_million"] = rs["deaths_per_million"].round(1)
    rs["cfr_pct"] = rs["cfr_pct"].round(2)
    rs["avg_stringency_2020"] = rs["avg_stringency_2020"].round(1)
    print(rs.to_string(index=False))

    _print_banner("GOVERNMENT INTERVENTION IMPACT (14-DAY-FORWARD GROWTH BY STRINGENCY TIER)")
    ts = summary_tables["tier_summary"].copy()
    for col in ["mean_growth_lag14_pct", "median_growth_lag14_pct", "q25_growth_lag14_pct", "q75_growth_lag14_pct"]:
        ts[col] = ts[col].round(2)
    print(ts.to_string(index=False))

    # Save country summary CSV
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    summary_tables["country_summary"].to_csv(SUMMARY_CSV, index=False)
    print(f"\nSaved summary metrics CSV: {SUMMARY_CSV}")

    # Generate static Matplotlib/Seaborn charts
    _print_banner("GENERATING STATIC CHARTS (MATPLOTLIB & SEABORN)")
    static_paths = generate_all_static_charts(processed_df, summary_tables, CHARTS_DIR)
    for p in static_paths:
        print(f"  [PNG] {p}")

    # Generate interactive Plotly HTML dashboards
    if not args.skip_interactive:
        _print_banner("GENERATING INTERACTIVE DASHBOARDS (PLOTLY)")
        interactive_paths = generate_all_interactive_charts(processed_df, summary_tables, INTERACTIVE_DIR)
        for p in interactive_paths:
            print(f"  [HTML] {p}")

    _print_banner("PIPELINE COMPLETED SUCCESSFULLY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

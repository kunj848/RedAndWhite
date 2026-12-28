"""Generate 7 publication-quality static Matplotlib & Seaborn charts (200 DPI)."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import matplotlib

matplotlib.use("Agg")  # Headless backend for reliable CLI/automated rendering

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", context="notebook", font_scale=1.0)

REGION_PALETTE = {
    "Asia": "#1f77b4",
    "Europe": "#ff7f0e",
    "North America": "#2ca02c",
    "South America": "#d62728",
    "Africa": "#9467bd",
    "Oceania": "#17becf",
}

FOCUS_COUNTRIES = ["India", "Italy", "United Kingdom", "South Korea"]


def _format_millions(val: float, _pos: int) -> str:
    if val >= 1e6:
        return f"{val / 1e6:.1f}M"
    if val >= 1e3:
        return f"{val / 1e3:.0f}K"
    return f"{val:.0f}"


def chart_01_global_trends(df: pd.DataFrame, out_dir: Path) -> Path:
    """Global aggregated daily cases, deaths, and verified recoveries/active cases."""
    daily = (
        df.groupby("date", as_index=False)
        .agg(
            cases_7d_ma=("cases_7d_ma", "sum"),
            deaths_7d_ma=("deaths_7d_ma", "sum"),
            total_cases=("total_cases", "sum"),
            total_deaths=("total_deaths", "sum"),
        )
        .sort_values("date")
    )

    # For recovery panel, restrict to countries with continuous reporting through 2021-08-04 (>= 10% reported)
    rec_cutoff = pd.Timestamp("2021-08-04")
    rec_df = df[df["date"] <= rec_cutoff].copy()
    valid_rec_countries = []
    for c, grp in rec_df.groupby("country"):
        if (
            grp["total_recovered"].notna().sum() > 400
            and grp["total_recovered"].max() > 1000
            and (grp["total_recovered"].max() / max(grp["total_cases"].max(), 1)) >= 0.10
        ):
            valid_rec_countries.append(c)

    rec_panel = (
        rec_df[rec_df["country"].isin(valid_rec_countries)]
        .groupby("date", as_index=False)
        .agg(
            total_cases=("total_cases", "sum"),
            total_recovered=("total_recovered", "sum"),
            active_cases=("active_cases", "sum"),
        )
        .sort_values("date")
    )

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 9.5), gridspec_kw={"height_ratios": [1.15, 1]})

    # Top panel: daily new cases (7d MA) & deaths (7d MA)
    l1 = ax1.fill_between(
        daily["date"], daily["cases_7d_ma"], color="#1f77b4", alpha=0.22
    )
    (line_cases,) = ax1.plot(
        daily["date"], daily["cases_7d_ma"], color="#1f77b4", linewidth=2.2, label="Daily New Cases (7d MA)"
    )
    ax1.set_ylabel("Daily New Cases (7-Day Avg)", color="#1f77b4", fontweight="bold")
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(_format_millions))
    ax1.tick_params(axis="y", labelcolor="#1f77b4")

    ax1b = ax1.twinx()
    (line_deaths,) = ax1b.plot(
        daily["date"],
        daily["deaths_7d_ma"],
        color="#d62728",
        linewidth=1.9,
        linestyle="--",
        label="Daily New Deaths (7d MA)",
    )
    ax1b.set_ylabel("Daily New Deaths (7-Day Avg)", color="#d62728", fontweight="bold")
    ax1b.yaxis.set_major_formatter(mticker.FuncFormatter(_format_millions))
    ax1b.tick_params(axis="y", labelcolor="#d62728")
    ax1b.grid(False)

    # Wave annotations
    wave_events = [
        ("2020-04-15", "First Wave\n(Spring 2020)", (32, 16)),
        ("2021-01-12", "Winter 2020–21\nWave", (-55, 10)),
        ("2021-05-05", "Delta Surge\n(Mid 2021)", (0, 22)),
        ("2022-01-20", "Omicron Peak\n(Early 2022)", (-68, -28)),
    ]
    for dt_str, label, offset in wave_events:
        dt = pd.Timestamp(dt_str)
        row = daily.iloc[(daily["date"] - dt).abs().argmin()]
        ax1.annotate(
            label,
            xy=(row["date"], row["cases_7d_ma"]),
            xytext=offset,
            textcoords="offset points",
            fontsize=8.5,
            fontweight="bold",
            color="#1e293b",
            ha="center",
            bbox=dict(boxstyle="round,pad=0.25", fc="#fffdf0", ec="#cbd5e1", alpha=0.92),
            arrowprops=dict(arrowstyle="->", color="#475569", lw=1.0),
        )

    ax1.set_title(
        "Aggregated Daily COVID-19 Cases & Deaths Across 12 Studied Countries (2020–2022)",
        fontsize=13,
        fontweight="bold",
        pad=10,
    )
    ax1.legend([line_cases, line_deaths], [line_cases.get_label(), line_deaths.get_label()], loc="upper left", frameon=True)
    ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))

    # Bottom panel: Verified cumulative cases, recoveries, and active cases
    ax2.plot(
        rec_panel["date"], rec_panel["total_cases"], color="#1f77b4", linewidth=2.2, label="Cumulative Cases"
    )
    ax2.plot(
        rec_panel["date"], rec_panel["total_recovered"], color="#2ca02c", linewidth=2.2, label="Cumulative Recoveries"
    )
    ax2.fill_between(
        rec_panel["date"], rec_panel["active_cases"], color="#ff7f0e", alpha=0.30, label="Active Cases"
    )
    ax2.axvline(rec_cutoff, color="#475569", linestyle=":", linewidth=1.5)
    ax2.text(
        rec_cutoff - pd.Timedelta(days=10),
        rec_panel["total_cases"].max() * 0.48,
        "JHU stopped global\nrecovery reporting\n(2021-08-04)",
        ha="right",
        fontsize=8.5,
        color="#334155",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#94a3b8", alpha=0.92),
    )
    ax2.set_title(
        f"Verified Cumulative Cases, Recoveries & Active Cases (Jan 2020 – Aug 2021, n={len(valid_rec_countries)} Countries with Continuous Recovery Data)",
        fontsize=12,
        fontweight="bold",
        pad=8,
    )
    ax2.set_ylabel("Cumulative Count", fontweight="bold")
    ax2.set_xlabel("Date", fontweight="bold")
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(_format_millions))
    ax2.legend(loc="upper left", frameon=True)
    ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))

    fig.suptitle(
        "Global COVID-19 Pandemic Trajectory: Cases, Deaths & Recoveries",
        fontsize=15.5,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.965])
    out_path = out_dir / "01_global_trends_cases_deaths_recoveries.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def chart_02_regional_comparison(df: pd.DataFrame, region_summary: pd.DataFrame, out_dir: Path) -> Path:
    """Stacked area chart of cumulative cases by region + horizontal bars per million."""
    pivot = (
        df.groupby(["date", "region"], as_index=False)["total_cases"]
        .sum()
        .pivot(index="date", columns="region", values="total_cases")
        .fillna(0)
    )
    region_order = region_summary["region"].tolist()
    pivot = pivot[region_order]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.2), gridspec_kw={"width_ratios": [1.3, 1]})

    colors = [REGION_PALETTE.get(r, "#64748b") for r in region_order]
    ax1.stackplot(pivot.index, pivot.T.values, labels=region_order, colors=colors, alpha=0.85)
    ax1.set_title("Cumulative Confirmed Cases by Region (2020–2022)", fontsize=12.5, fontweight="bold", pad=10)
    ax1.set_ylabel("Cumulative Cases", fontweight="bold")
    ax1.set_xlabel("Date", fontweight="bold")
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(_format_millions))
    ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=5))
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax1.legend(loc="upper left", frameon=True, title="Region")

    # Right panel: normalized cases & deaths per million (dual horizontal bars using twin x-axis)
    rs = region_summary.sort_values("cases_per_million", ascending=True).reset_index(drop=True)
    y = np.arange(len(rs))
    bar_h = 0.36
    bars_cases = ax2.barh(
        y + bar_h / 2, rs["cases_per_million"], height=bar_h, color="#2563eb", label="Cases per Million"
    )
    ax2.set_yticks(y)
    ax2.set_yticklabels(rs["region"], fontweight="bold")
    ax2.set_xlabel("Total Cases per Million", color="#2563eb", fontweight="bold")
    ax2.tick_params(axis="x", labelcolor="#2563eb")
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(_format_millions))

    ax2b = ax2.twiny()
    bars_deaths = ax2b.barh(
        y - bar_h / 2, rs["deaths_per_million"], height=bar_h, color="#dc2626", alpha=0.85, label="Deaths per Million"
    )
    ax2b.set_xlabel("Total Deaths per Million", color="#dc2626", fontweight="bold")
    ax2b.tick_params(axis="x", labelcolor="#dc2626")
    ax2b.grid(False)

    ax2.set_title("Per-Million Burden by Region (as of Dec 2022)", fontsize=12.5, fontweight="bold", pad=28)
    for rect in bars_cases:
        w = rect.get_width()
        ax2.text(w + rs["cases_per_million"].max() * 0.015, rect.get_y() + rect.get_height() / 2, f"{w:,.0f}", va="center", fontsize=8, color="#1e3a8a")
    for rect in bars_deaths:
        w = rect.get_width()
        ax2b.text(w + rs["deaths_per_million"].max() * 0.02, rect.get_y() + rect.get_height() / 2, f"{w:,.0f}", va="center", fontsize=8, color="#991b1b")

    ax2.set_xlim(0, rs["cases_per_million"].max() * 1.22)
    ax2b.set_xlim(0, rs["deaths_per_million"].max() * 1.25)
    ax2.legend([bars_cases, bars_deaths], ["Cases per Million (bottom axis)", "Deaths per Million (top axis)"], loc="lower right", frameon=True, fontsize=8.5)

    fig.suptitle("Regional COVID-19 Comparison: Absolute vs. Population-Normalized Impact", fontsize=14.5, fontweight="bold", y=1.01)
    plt.tight_layout()
    out_path = out_dir / "02_regional_comparison_overview.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def chart_03_country_small_multiples(df: pd.DataFrame, out_dir: Path) -> Path:
    """3x4 small multiples grid of daily new cases per million (7-day MA) for all 12 countries."""
    countries = sorted(df["country"].unique())
    fig, axes = plt.subplots(3, 4, figsize=(16, 10), sharex=True)
    axes_flat = axes.flatten()

    for ax, country in zip(axes_flat, countries):
        sub = df[df["country"] == country].sort_values("date")
        region = sub["region"].iloc[0]
        color = REGION_PALETTE.get(region, "#1f77b4")

        ax.fill_between(sub["date"], sub["new_cases_per_million_7d"], color=color, alpha=0.22)
        ax.plot(sub["date"], sub["new_cases_per_million_7d"], color=color, linewidth=1.6)

        peak_idx = sub["new_cases_per_million_7d"].idxmax()
        peak_row = sub.loc[peak_idx]
        ax.scatter([peak_row["date"]], [peak_row["new_cases_per_million_7d"]], color="#111827", s=22, zorder=5)
        ax.text(
            0.03,
            0.84,
            f"Peak: {peak_row['new_cases_per_million_7d']:,.0f}/M\n({peak_row['date'].strftime('%b %Y')})",
            transform=ax.transAxes,
            fontsize=7.8,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#cbd5e1", alpha=0.88),
        )
        ax.set_title(f"{country} ({region})", fontsize=10.5, fontweight="bold")
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=9))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
        ax.tick_params(axis="both", labelsize=8)
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))

    for ax in axes[:, 0]:
        ax.set_ylabel("New Cases / 1M\n(7-Day Avg)", fontsize=9, fontweight="bold")

    fig.suptitle(
        "Daily New COVID-19 Cases per Million (7-Day Moving Average) — All 12 Countries (2020–2022)",
        fontsize=14.5,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.965])
    out_path = out_dir / "03_country_daily_cases_7day_ma.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def chart_04_cfr_and_recovery(country_summary: pd.DataFrame, out_dir: Path) -> Path:
    """Case Fatality Rate (%) across all 12 countries and verified recovery rate (%)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 6.2))

    # Left: CFR sorted descending
    cfr_df = country_summary.sort_values("final_cfr_pct", ascending=True)
    colors_cfr = [REGION_PALETTE.get(r, "#64748b") for r in cfr_df["region"]]
    bars1 = ax1.barh(cfr_df["country"], cfr_df["final_cfr_pct"], color=colors_cfr, edgecolor="#1e293b", linewidth=0.4)
    ax1.set_title("Case Fatality Rate (CFR %) by Country\n(Cumulative Deaths / Cases, Dec 2022)", fontsize=12, fontweight="bold", pad=10)
    ax1.set_xlabel("Case Fatality Rate (%)", fontweight="bold")
    ax1.set_xlim(0, cfr_df["final_cfr_pct"].max() * 1.2)
    for rect in bars1:
        w = rect.get_width()
        ax1.text(w + 0.04, rect.get_y() + rect.get_height() / 2, f"{w:.2f}%", va="center", fontsize=8.8, fontweight="bold")

    # Right: Verified recovery rate (only countries with valid non-null reporting)
    rec_df = country_summary.dropna(subset=["verified_recovery_rate_pct"]).sort_values(
        "verified_recovery_rate_pct", ascending=True
    )
    excluded = sorted(set(country_summary["country"]) - set(rec_df["country"]))
    colors_rec = [REGION_PALETTE.get(r, "#64748b") for r in rec_df["region"]]
    bars2 = ax2.barh(
        rec_df["country"], rec_df["verified_recovery_rate_pct"], color=colors_rec, edgecolor="#1e293b", linewidth=0.4
    )
    ax2.set_title("Verified Recovery Rate (%) — Last Valid JHU Report\n(Through Aug 4, 2021 Window)", fontsize=12, fontweight="bold", pad=10)
    ax2.set_xlabel("Recovery Rate (%)", fontweight="bold")
    ax2.set_xlim(0, 112)
    for rect, dt_str in zip(bars2, rec_df["last_recovery_date"]):
        w = rect.get_width()
        ax2.text(w + 1.0, rect.get_y() + rect.get_height() / 2, f"{w:.1f}% ({dt_str[:7]})", va="center", fontsize=8.2, fontweight="bold")

    if excluded:
        ax2.text(
            0.02,
            0.03,
            f"Note: {', '.join(excluded)} excluded due to\ndiscontinued/incomplete JHU recovery reporting.",
            transform=ax2.transAxes,
            fontsize=8,
            color="#334155",
            bbox=dict(boxstyle="round,pad=0.3", fc="#f8fafc", ec="#cbd5e1"),
        )

    # Shared region legend below
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in REGION_PALETTE.values()]
    fig.legend(
        handles,
        list(REGION_PALETTE.keys()),
        title="Region",
        loc="lower center",
        ncol=6,
        frameon=True,
        bbox_to_anchor=(0.5, -0.02),
    )
    fig.suptitle("COVID-19 Severity & Recovery Metrics Across Countries", fontsize=14.5, fontweight="bold", y=1.01)
    plt.tight_layout(rect=[0, 0.05, 1, 0.98])
    out_path = out_dir / "04_cfr_and_recovery_rates.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def chart_05_intervention_impact(df: pd.DataFrame, out_dir: Path) -> Path:
    """2x2 dual-axis grid comparing daily cases per million vs. OxCGRT stringency (2020–2021)."""
    sub_all = df[df["date"] <= pd.Timestamp("2021-12-31")].copy()
    fig, axes = plt.subplots(2, 2, figsize=(15, 9.2), sharex=True)
    axes_flat = axes.flatten()

    for ax, country in zip(axes_flat, FOCUS_COUNTRIES):
        sub = sub_all[sub_all["country"] == country].sort_values("date")
        ax.fill_between(sub["date"], sub["new_cases_per_million_7d"], color="#2563eb", alpha=0.22)
        (l_cases,) = ax.plot(
            sub["date"], sub["new_cases_per_million_7d"], color="#2563eb", linewidth=1.9, label="New Cases / 1M (7d MA)"
        )
        ax.set_ylabel("New Cases / 1M (7d MA)", color="#2563eb", fontsize=9.5, fontweight="bold")
        ax.tick_params(axis="y", labelcolor="#2563eb")

        axb = ax.twinx()
        (l_str,) = axb.step(
            sub["date"],
            sub["stringency_index"],
            where="post",
            color="#dc2626",
            linewidth=1.7,
            linestyle="--",
            label="Stringency Index (0–100)",
        )
        axb.set_ylabel("Stringency Index", color="#dc2626", fontsize=9.5, fontweight="bold")
        axb.set_ylim(0, 105)
        axb.tick_params(axis="y", labelcolor="#dc2626")
        axb.grid(False)

        # Mark first strict lockdown onset (stringency >= 70)
        high_days = sub[sub["stringency_index"] >= 70]
        if not high_days.empty:
            onset = high_days.iloc[0]["date"]
            ax.axvline(onset, color="#0f172a", linestyle=":", linewidth=1.5)
            ax.text(
                onset + pd.Timedelta(days=10),
                ax.get_ylim()[1] * 0.56,
                f"Stringency ≥ 70\n{onset.strftime('%Y-%m-%d')}",
                fontsize=7.8,
                fontweight="bold",
                color="#0f172a",
                bbox=dict(boxstyle="round,pad=0.2", fc="#fef3c7", ec="#d97706", alpha=0.93),
            )

        ax.set_title(f"{country} — Policy Strictness vs. Case Wave", fontsize=11.5, fontweight="bold", pad=8)
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
        ax.legend([l_cases, l_str], [l_cases.get_label(), l_str.get_label()], loc="upper right", fontsize=8, frameon=True)

    fig.suptitle(
        "Impact of Government Interventions (Oxford Stringency Index) vs. COVID-19 Cases (2020–2021)",
        fontsize=14.5,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    out_path = out_dir / "05_government_intervention_impact.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def chart_06_stringency_vs_growth(
    df: pd.DataFrame, lockdown_comparison: pd.DataFrame, out_dir: Path
) -> Path:
    """Boxplot of 14-day-forward case growth by stringency tier + pre/post lockdown shift."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.4), gridspec_kw={"width_ratios": [1.05, 1.15]})

    plot_df = df.dropna(subset=["stringency_tier", "growth_rate_lag14_pct"]).copy()
    # Clip extreme display tails gently so boxplot IQR stays crisp while noting outliers
    plot_df["growth_display"] = plot_df["growth_rate_lag14_pct"].clip(-80, 180)
    tier_order = ["Low (<30)", "Moderate (30-60)", "High (60-80)", "Very High (80+)"]
    tier_colors = ["#93c5fd", "#60a5fa", "#f59e0b", "#ef4444"]

    sns.boxplot(
        data=plot_df,
        x="stringency_tier",
        y="growth_display",
        order=tier_order,
        hue="stringency_tier",
        hue_order=tier_order,
        palette=tier_colors,
        legend=False,
        showfliers=False,
        width=0.55,
        ax=ax1,
    )
    # Add median labels
    for i, tier in enumerate(tier_order):
        sub = plot_df[plot_df["stringency_tier"] == tier]["growth_rate_lag14_pct"]
        if not sub.empty:
            med = sub.median()
            ax1.text(
                i,
                med + 31,
                f"Med:\n{med:+.1f}%",
                ha="center",
                va="bottom",
                fontsize=8.2,
                fontweight="bold",
                color="#0f172a",
                bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#94a3b8", alpha=0.9),
            )
    ax1.axhline(0, color="#0f172a", linestyle="--", linewidth=1.1, alpha=0.7)
    ax1.set_title(
        "14-Day-Forward Weekly Case Growth Rate\nby Government Stringency Tier",
        fontsize=12,
        fontweight="bold",
        pad=10,
    )
    ax1.set_xlabel("Government Stringency Tier (Day t)", fontweight="bold")
    ax1.set_ylabel("Weekly Case Growth Rate at Day t+14 (%)", fontweight="bold")
    ax1.set_ylim(-85, 130)

    # Right panel: dumbbell plot of Pre-lockdown vs Post-lockdown (+21d) growth
    if not lockdown_comparison.empty:
        lc = lockdown_comparison.sort_values("pre_lockdown_growth_pct", ascending=True).reset_index(drop=True)
        y = np.arange(len(lc))
        for i, row in lc.iterrows():
            ax2.plot(
                [row["pre_lockdown_growth_pct"], row["post_21d_growth_pct"]],
                [i, i],
                color="#64748b",
                linewidth=2.0,
                zorder=1,
            )
        ax2.scatter(
            lc["pre_lockdown_growth_pct"], y, color="#ef4444", s=80, zorder=3, label="At Lockdown Onset (Stringency ≥ 70)"
        )
        ax2.scatter(
            lc["post_21d_growth_pct"], y, color="#16a34a", s=80, zorder=3, label="21 Days After Lockdown Onset"
        )
        ax2.axvline(0, color="#0f172a", linestyle="--", linewidth=1.0, alpha=0.7)
        ax2.set_yticks(y)
        ax2.set_yticklabels(lc["country"], fontweight="bold")
        ax2.set_xlabel("7-Day Avg Weekly Case Growth Rate (%)", fontweight="bold")
        ax2.set_title(
            "Case Growth Rate Before vs. 21 Days After\nFirst Strict Lockdown (Stringency ≥ 70)",
            fontsize=12,
            fontweight="bold",
            pad=10,
        )
        ax2.legend(loc="lower right", frameon=True, fontsize=8.5)
    else:
        ax2.text(0.5, 0.5, "Insufficient lockdown onset data", ha="center", va="center")

    fig.suptitle(
        "Evaluating Policy Effectiveness: Stringency Level vs. Subsequent Case Growth",
        fontsize=14.5,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    out_path = out_dir / "06_stringency_vs_growth_correlation.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def chart_07_correlation_and_outliers(df: pd.DataFrame, out_dir: Path) -> Path:
    """Correlation heatmap of numerical metrics + log-scale boxplot highlighting wave outliers."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.4), gridspec_kw={"width_ratios": [1.05, 1.15]})

    corr_cols = {
        "cases_per_million": "Cases / 1M",
        "deaths_per_million": "Deaths / 1M",
        "new_cases_per_million_7d": "Daily Cases/1M\n(7d MA)",
        "cfr_pct": "CFR (%)",
        "stringency_index": "Stringency\nIndex",
        "weekly_growth_rate_pct": "Weekly\nGrowth (%)",
        "growth_rate_lag14_pct": "Growth\nt+14d (%)",
    }
    corr_df = df[list(corr_cols.keys())].rename(columns=corr_cols).corr()
    mask = np.triu(np.ones_like(corr_df, dtype=bool), k=1)

    sns.heatmap(
        corr_df,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        vmin=-1,
        vmax=1,
        center=0,
        square=True,
        linewidths=0.6,
        cbar_kws={"shrink": 0.8},
        ax=ax1,
    )
    ax1.set_title("Correlation Matrix of Epidemiological & Policy Metrics", fontsize=12, fontweight="bold", pad=10)
    ax1.tick_params(axis="x", rotation=30, labelsize=8.5)
    ax1.tick_params(axis="y", rotation=0, labelsize=8.5)

    # Right: log-scale boxplot of daily new cases per million (> 0) to highlight wave outliers
    pos_df = df[df["new_cases_per_million_7d"] >= 1].copy()
    order = (
        pos_df.groupby("country")["new_cases_per_million_7d"]
        .median()
        .sort_values(ascending=True)
        .index.tolist()
    )
    sns.boxplot(
        data=pos_df,
        x="new_cases_per_million_7d",
        y="country",
        order=order,
        hue="country",
        hue_order=order,
        palette="viridis",
        legend=False,
        fliersize=2.2,
        ax=ax2,
    )
    ax2.set_xscale("log")
    ax2.set_title("Distribution & Wave-Peak Outliers\n(Daily New Cases per Million, Log Scale)", fontsize=12, fontweight="bold", pad=10)
    ax2.set_xlabel("Daily New Cases per Million (7-Day Avg, log scale)", fontweight="bold")
    ax2.set_ylabel("")
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))

    fig.suptitle("Feature Relationships & Country-Level Outlier Detection", fontsize=14.5, fontweight="bold", y=1.01)
    plt.tight_layout()
    out_path = out_dir / "07_correlation_heatmap_and_outliers.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def generate_all_static_charts(
    df: pd.DataFrame, summary_tables: Dict[str, pd.DataFrame], charts_dir: Path
) -> List[Path]:
    """Generate all 7 static Matplotlib/Seaborn PNG charts and return their paths."""
    charts_dir.mkdir(parents=True, exist_ok=True)
    paths = [
        chart_01_global_trends(df, charts_dir),
        chart_02_regional_comparison(df, summary_tables["region_summary"], charts_dir),
        chart_03_country_small_multiples(df, charts_dir),
        chart_04_cfr_and_recovery(summary_tables["country_summary"], charts_dir),
        chart_05_intervention_impact(df, charts_dir),
        chart_06_stringency_vs_growth(df, summary_tables["lockdown_comparison"], charts_dir),
        chart_07_correlation_and_outliers(df, charts_dir),
    ]
    return paths

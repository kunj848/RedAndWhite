"""Generate 4 interactive Plotly HTML dashboards."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

REGION_COLORS = {
    "Asia": "#1f77b4",
    "Europe": "#ff7f0e",
    "North America": "#2ca02c",
    "South America": "#d62728",
    "Africa": "#9467bd",
    "Oceania": "#17becf",
}


def build_interactive_global_timeline(df: pd.DataFrame) -> go.Figure:
    """Multi-country interactive timeline with metric dropdown & range slider."""
    countries = sorted(df["country"].unique())
    metrics = [
        ("cases_7d_ma", "Daily New Cases (7d MA)", "Cases per Day"),
        ("new_cases_per_million_7d", "New Cases per Million (7d MA)", "Cases per Million / Day"),
        ("deaths_7d_ma", "Daily Deaths (7d MA)", "Deaths per Day"),
        ("stringency_index", "Oxford Stringency Index (0–100)", "Stringency Index"),
    ]

    fig = go.Figure()
    for m_idx, (col, label, _yaxis) in enumerate(metrics):
        for country in countries:
            sub = df[df["country"] == country].sort_values("date")
            fig.add_trace(
                go.Scatter(
                    x=sub["date"],
                    y=sub[col].round(2),
                    mode="lines",
                    name=country,
                    visible=(m_idx == 0),
                    hovertemplate=(
                        f"<b>{country}</b><br>"
                        "Date: %{x|%Y-%m-%d}<br>"
                        f"{label}: %{{y:,.2f}}<extra></extra>"
                    ),
                )
            )

    n_countries = len(countries)
    buttons = []
    for m_idx, (_col, label, yaxis_title) in enumerate(metrics):
        vis = [False] * (len(metrics) * n_countries)
        for c_idx in range(n_countries):
            vis[m_idx * n_countries + c_idx] = True
        buttons.append(
            dict(
                label=label,
                method="update",
                args=[
                    {"visible": vis},
                    {
                        "title": f"COVID-19 Interactive Timeline — {label} (2020–2022)",
                        "yaxis": {"title": yaxis_title},
                    },
                ],
            )
        )

    fig.update_layout(
        title="COVID-19 Interactive Timeline — Daily New Cases (7d MA) (2020–2022)",
        template="plotly_white",
        height=640,
        hovermode="x unified",
        xaxis=dict(
            title="Date",
            rangeslider=dict(visible=True),
            type="date",
        ),
        yaxis=dict(title="Cases per Day"),
        legend=dict(title="Country (click to toggle)", orientation="v"),
        updatemenus=[
            dict(
                buttons=buttons,
                direction="down",
                x=0.01,
                y=1.14,
                xanchor="left",
                yanchor="top",
                showactive=True,
                bgcolor="#f8fafc",
                bordercolor="#cbd5e1",
            )
        ],
    )
    return fig


def build_interactive_world_choropleth(country_summary: pd.DataFrame) -> go.Figure:
    """Interactive world choropleth of cumulative cases per million across studied countries."""
    fig = px.choropleth(
        country_summary,
        locations="iso_code",
        color="cases_per_million",
        hover_name="country",
        color_continuous_scale="YlOrRd",
        labels={"cases_per_million": "Cases per Million"},
        hover_data={
            "iso_code": False,
            "region": True,
            "total_cases": ":,.0f",
            "total_deaths": ":,.0f",
            "cases_per_million": ":,.0f",
            "deaths_per_million": ":,.0f",
            "final_cfr_pct": ":.2f",
            "max_stringency": ":.1f",
        },
        title="Global COVID-19 Burden Across 12 Studied Countries (Cases per Million, Dec 2022)",
    )
    fig.update_layout(
        template="plotly_white",
        height=600,
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type="natural earth",
            landcolor="#f1f5f9",
        ),
        margin=dict(l=10, r=10, t=65, b=10),
    )
    return fig


def build_interactive_intervention_impact(df: pd.DataFrame) -> go.Figure:
    """Dual-axis interactive policy stringency vs. daily new cases per million with country dropdown."""
    countries = sorted(df["country"].unique())
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    for i, country in enumerate(countries):
        sub = df[df["country"] == country].sort_values("date")
        visible = i == 0
        fig.add_trace(
            go.Scatter(
                x=sub["date"],
                y=sub["new_cases_per_million_7d"].round(2),
                name="New Cases / 1M (7d MA)",
                fill="tozeroy",
                fillcolor="rgba(37, 99, 235, 0.18)",
                line=dict(color="#2563eb", width=2.2),
                visible=visible,
                hovertemplate="Date: %{x|%Y-%m-%d}<br>Cases/1M (7d): %{y:,.1f}<extra></extra>",
            ),
            secondary_y=False,
        )
        fig.add_trace(
            go.Scatter(
                x=sub["date"],
                y=sub["stringency_index"].round(1),
                name="Stringency Index (0–100)",
                line=dict(color="#dc2626", width=2.0, dash="dash", shape="hv"),
                visible=visible,
                hovertemplate="Date: %{x|%Y-%m-%d}<br>Stringency: %{y:.1f}<extra></extra>",
            ),
            secondary_y=True,
        )

    buttons = []
    for i, country in enumerate(countries):
        vis = [False] * (2 * len(countries))
        vis[2 * i] = True
        vis[2 * i + 1] = True
        buttons.append(
            dict(
                label=country,
                method="update",
                args=[
                    {"visible": vis},
                    {"title": f"Government Stringency vs. COVID-19 Cases — {country} (2020–2022)"},
                ],
            )
        )

    fig.update_layout(
        title=f"Government Stringency vs. COVID-19 Cases — {countries[0]} (2020–2022)",
        template="plotly_white",
        height=600,
        hovermode="x unified",
        updatemenus=[
            dict(
                buttons=buttons,
                direction="down",
                x=0.01,
                y=1.14,
                xanchor="left",
                yanchor="top",
                bgcolor="#f8fafc",
                bordercolor="#cbd5e1",
            )
        ],
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(title="Date", rangeslider=dict(visible=True)),
    )
    fig.update_yaxes(title_text="New Cases per Million (7d MA)", secondary_y=False, color="#2563eb")
    fig.update_yaxes(title_text="Oxford Stringency Index (0–100)", secondary_y=True, range=[0, 105], color="#dc2626")
    return fig


def build_interactive_bubble_dashboard(df: pd.DataFrame) -> go.Figure:
    """Animated monthly bubble chart: average stringency vs. cumulative cases per million."""
    monthly = (
        df.assign(year_month=df["date"].dt.to_period("M").astype(str))
        .groupby(["year_month", "country", "iso_code", "region"], as_index=False)
        .agg(
            avg_stringency=("stringency_index", "mean"),
            cases_per_million=("cases_per_million", "max"),
            deaths_per_million=("deaths_per_million", "max"),
            total_cases=("total_cases", "max"),
            total_deaths=("total_deaths", "max"),
            cfr_pct=("cfr_pct", "last"),
        )
        .sort_values(["year_month", "country"])
    )
    monthly["bubble_size"] = monthly["total_deaths"].clip(lower=1)

    max_cases_pm = monthly["cases_per_million"].max() * 1.12
    fig = px.scatter(
        monthly,
        x="avg_stringency",
        y="cases_per_million",
        animation_frame="year_month",
        animation_group="country",
        size="bubble_size",
        size_max=55,
        color="region",
        color_discrete_map=REGION_COLORS,
        hover_name="country",
        text="iso_code",
        range_x=[0, 102],
        range_y=[0, max_cases_pm],
        hover_data={
            "bubble_size": False,
            "iso_code": False,
            "avg_stringency": ":.1f",
            "cases_per_million": ":,.0f",
            "deaths_per_million": ":,.0f",
            "total_cases": ":,.0f",
            "total_deaths": ":,.0f",
            "cfr_pct": ":.2f",
        },
        labels={
            "avg_stringency": "Monthly Avg. Government Stringency Index (0–100)",
            "cases_per_million": "Cumulative Cases per Million",
            "region": "Region",
            "year_month": "Month",
        },
        title="Country Comparison Over Time: Stringency vs. Cases per Million (Bubble Size = Total Deaths)",
    )
    fig.update_traces(textposition="top center", textfont=dict(size=9))
    fig.update_layout(
        template="plotly_white",
        height=640,
        margin=dict(t=75, b=40),
    )
    return fig


def generate_all_interactive_charts(
    df: pd.DataFrame, summary_tables: Dict[str, pd.DataFrame], interactive_dir: Path
) -> List[Path]:
    """Generate and save all 4 standalone interactive Plotly HTML files."""
    interactive_dir.mkdir(parents=True, exist_ok=True)
    outputs = [
        ("01_interactive_global_timeline.html", build_interactive_global_timeline(df)),
        ("02_interactive_world_choropleth.html", build_interactive_world_choropleth(summary_tables["country_summary"])),
        ("03_interactive_intervention_impact.html", build_interactive_intervention_impact(df)),
        ("04_interactive_country_comparison_dashboard.html", build_interactive_bubble_dashboard(df)),
    ]

    paths: List[Path] = []
    for filename, fig in outputs:
        out_path = interactive_dir / filename
        fig.write_html(out_path, include_plotlyjs="cdn", full_html=True)
        paths.append(out_path)
    return paths

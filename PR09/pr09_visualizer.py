"""PR 09: Visualizer — Pandas Analyzer & Data Visualization.

Red & White Skill Education — Python Practical Project (PR 09)

Implements:
- OOP Architecture: `BaseDataAnalyzer` (parent) -> `SalesDataAnalyzer` (child)
  using `super()`, method overriding, and operator overloading (`__len__`, `__add__`, `__str__`).
- NumPy Array Operations (A): creation, 1D/2D indexing, slicing, boolean filtering.
- Math, Combine & Split (B): element-wise math, concat, merge, join, split.
- Search, Sort, Filter & Aggregations (C): groupby, transform, sum, mean, count.
- Statistical Analysis (D): describe, std, var, quantile, correlation matrix.
- Pivot Table & Label Re-indexing (Advanced).
- Matplotlib Visualizations (E): Bar, Line, Scatter, Pie, Histogram, Stack Plot, 2x2 Subplots.
- Seaborn Visualizations (F): Boxplot, Violin plot, Correlation Heatmap, Regression plot.
- Interactive Console Menu (Options 1–8) + headless `--demo` mode.

Usage:
    python pr09_visualizer.py          # Interactive menu-driven CLI
    python pr09_visualizer.py --demo   # Run full pipeline & save all 8 PNG charts
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
DEFAULT_SALES_CSV = DATA_DIR / "sales_data.csv"
TARGETS_CSV = DATA_DIR / "region_targets.csv"
CHARTS_DIR = PROJECT_DIR / "outputs" / "charts"

sns.set_theme(style="whitegrid", context="notebook")


class BaseDataAnalyzer:
    """Base class encapsulating CSV loading, state checks, and figure tracking."""

    def __init__(self, file_path: Optional[str | Path] = None) -> None:
        self.file_path: Optional[Path] = Path(file_path) if file_path else None
        self.data: Optional[pd.DataFrame] = None
        self.last_figure: Optional[plt.Figure] = None

    def _resolve_path(self, file_path: str | Path) -> Path:
        """Resolve a user-supplied path against CWD first, then PR09/."""
        candidate = Path(file_path)
        if candidate.exists():
            return candidate
        project_candidate = PROJECT_DIR / candidate
        if project_candidate.exists():
            return project_candidate
        return candidate

    def load_data(self, file_path: str | Path) -> bool:
        """Load a CSV dataset with robust exception handling."""
        resolved = self._resolve_path(file_path)
        try:
            df = pd.read_csv(resolved)
            if df.empty:
                print(f"Error: The file '{resolved}' is empty.")
                return False
            self.data = df
            self.file_path = resolved
            print("Dataset loaded successfully!")
            return True
        except FileNotFoundError:
            print(f"Error: File not found -> '{file_path}'. Please check the path and try again.")
            return False
        except pd.errors.EmptyDataError:
            print(f"Error: The file '{resolved}' contains no data.")
            return False
        except pd.errors.ParserError as exc:
            print(f"Error: Could not parse CSV file '{resolved}': {exc}")
            return False
        except Exception as exc:
            print(f"Unexpected error while loading '{resolved}': {exc}")
            return False

    def require_data(self) -> bool:
        """Verify that a dataset has been loaded before running operations."""
        if self.data is None or self.data.empty:
            print("No dataset loaded yet! Please select Option 1 (Load Dataset) first.")
            return False
        return True

    def summary(self) -> str:
        """Return a brief summary string (overridden by subclasses)."""
        if self.data is None:
            return "BaseDataAnalyzer(no dataset loaded)"
        return f"BaseDataAnalyzer(rows={len(self.data)}, cols={self.data.shape[1]})"


class SalesDataAnalyzer(BaseDataAnalyzer):
    """Comprehensive sales data analysis and visualization class."""

    def __init__(self, file_path: Optional[str | Path] = None) -> None:
        super().__init__(file_path)
        self.region_targets: Optional[pd.DataFrame] = None
        if file_path:
            self.load_data(file_path)

    def load_data(self, file_path: str | Path) -> bool:
        """Load sales CSV using parent method and normalize Date/Year dtypes."""
        loaded = super().load_data(file_path)
        if not loaded or self.data is None:
            return False
        if "Date" in self.data.columns:
            self.data["Date"] = pd.to_datetime(self.data["Date"], errors="coerce")
        if "Year" in self.data.columns:
            self.data["Year"] = pd.to_numeric(self.data["Year"], errors="coerce").astype("Int64")
        if TARGETS_CSV.exists():
            self.region_targets = pd.read_csv(TARGETS_CSV)
        return True

    # ---------------- Operator Overloading ----------------
    def __len__(self) -> int:
        return 0 if self.data is None else len(self.data)

    def __add__(self, other: "SalesDataAnalyzer") -> "SalesDataAnalyzer":
        """Combine two SalesDataAnalyzer objects via pandas.concat."""
        if not isinstance(other, SalesDataAnalyzer):
            return NotImplemented
        frames = [df for df in (self.data, other.data) if df is not None]
        combined = SalesDataAnalyzer()
        if frames:
            combined.data = pd.concat(frames, ignore_index=True)
        return combined

    def __str__(self) -> str:
        return self.summary()

    def __repr__(self) -> str:
        return f"SalesDataAnalyzer(file_path={self.file_path!r}, rows={len(self)})"

    def summary(self) -> str:
        """Overridden summary displaying sales KPIs."""
        if self.data is None:
            return "SalesDataAnalyzer: No dataset loaded."
        total_sales = self.data["Sales"].sum() if "Sales" in self.data.columns else 0.0
        total_profit = self.data["Profit"].sum() if "Profit" in self.data.columns else 0.0
        missing = int(self.data.isna().sum().sum())
        return (
            f"SalesDataAnalyzer | Rows: {len(self.data)} | Cols: {self.data.shape[1]} | "
            f"Total Sales: ${total_sales:,.2f} | Total Profit: ${total_profit:,.2f} | "
            f"Missing Cells: {missing}"
        )

    # ---------------- Option 2: Explore Data ----------------
    def explore_data(self, choice: Optional[str] = None) -> None:
        if not self.require_data():
            return
        assert self.data is not None

        if choice is None:
            print("\n== Explore Data ==")
            print("1. Display the first 5 rows")
            print("2. Display the last 5 rows")
            print("3. Display column names")
            print("4. Display data types")
            print("5. Display basic info")
            choice = input("Enter your choice: ").strip()

        print()
        if choice == "1":
            print(self.data.head(5).to_string())
        elif choice == "2":
            print(self.data.tail(5).to_string())
        elif choice == "3":
            print("Columns:", list(self.data.columns))
        elif choice == "4":
            print(self.data.dtypes.to_string())
        elif choice == "5":
            self.data.info()
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

    # ---------------- Requirement A: NumPy Array Operations ----------------
    def numpy_array_operations(self) -> Dict[str, object]:
        if not self.require_data():
            return {}
        assert self.data is not None

        sales_arr = self.data["Sales"].to_numpy(dtype=float)
        profit_arr = self.data["Profit"].to_numpy(dtype=float)
        qty_arr = self.data["Quantity"].to_numpy(dtype=float)

        matrix = np.column_stack([qty_arr, sales_arr, profit_arr])
        valid_sales = sales_arr[~np.isnan(sales_arr)]

        result = {
            "shape": matrix.shape,
            "first_5_sales": np.round(sales_arr[:5], 2),
            "last_5_sales": np.round(sales_arr[-5:], 2),
            "every_30th_sale": np.round(sales_arr[::30], 2),
            "top_right_3x3": np.round(matrix[:3, :], 2),
            "high_sales_count_gt_5000": int(np.sum(valid_sales > 5000)),
        }

        print("\n== NumPy Array Creation, Indexing & Slicing ==")
        print(f"Combined 2D array shape (Quantity, Sales, Profit): {result['shape']}")
        print(f"First 5 Sales (arr[:5])      : {result['first_5_sales']}")
        print(f"Last 5 Sales  (arr[-5:])     : {result['last_5_sales']}")
        print(f"Every 30th Sale (arr[::30])  : {result['every_30th_sale']}")
        print(f"First 3 rows x 3 cols:\n{result['top_right_3x3']}")
        print(f"Transactions with Sales > $5,000 (boolean mask): {result['high_sales_count_gt_5000']}")
        return result

    # ---------------- Requirement B: Math, Combine & Split ----------------
    def mathematical_operations(self) -> pd.DataFrame:
        if not self.require_data():
            return pd.DataFrame()
        assert self.data is not None

        df = self.data.copy()
        df["UnitPrice"] = np.where(df["Quantity"] > 0, df["Sales"] / df["Quantity"], np.nan)
        df["ProfitMarginPct"] = np.where(df["Sales"] > 0, (df["Profit"] / df["Sales"]) * 100.0, np.nan)
        df["NetProfitAfterTax"] = df["Profit"] * 0.85

        self.data = df
        print("\n== Element-Wise Mathematical Operations ==")
        print("Added columns: UnitPrice, ProfitMarginPct, NetProfitAfterTax")
        cols = ["SalesID", "Product", "Quantity", "Sales", "UnitPrice", "ProfitMarginPct", "NetProfitAfterTax"]
        print(df[cols].head(5).round(2).to_string())
        return df[cols].head(5)

    def combine_and_split_data(self) -> Dict[str, object]:
        if not self.require_data():
            return {}
        assert self.data is not None

        # 1. Split by Region
        region_splits: Dict[str, pd.DataFrame] = {
            reg: grp.copy() for reg, grp in self.data.groupby("Region")
        }

        # 2. Combine via concat & operator overloading (+)
        part_a = SalesDataAnalyzer()
        part_a.data = self.data.iloc[:90].copy()
        part_b = SalesDataAnalyzer()
        part_b.data = self.data.iloc[90:].copy()
        combined_plus = part_a + part_b

        # 3. Combine via merge() with region_targets.csv
        merged = self.data.copy()
        if self.region_targets is not None:
            merged = pd.merge(merged, self.region_targets, on="Region", how="left")

        # 4. Combine via DataFrame.join()
        region_avg_sales = self.data.groupby("Region")["Sales"].mean().rename("RegionAvgSales")
        joined = self.data.set_index("Region").join(region_avg_sales).reset_index()

        print("\n== Combine & Split DataFrames ==")
        print("Split row counts by Region:")
        for reg, rdf in region_splits.items():
            print(f"  - {reg:11s}: {len(rdf)} rows")
        print(f"Concat via `+` operator overloading (part_a + part_b): {len(combined_plus)} rows")
        if self.region_targets is not None:
            print(f"Merged with region_targets.csv (columns): {list(merged.columns)}")
        print(f"Joined RegionAvgSales shape: {joined.shape}")
        return {
            "region_splits": region_splits,
            "combined_rows": len(combined_plus),
            "merged_preview": merged.head(3),
            "joined_preview": joined.head(3),
        }

    # ---------------- Requirement C: Search, Sort, Filter & Aggregations ----------------
    def search_sort_filter(
        self,
        product: Optional[str] = None,
        region: Optional[str] = None,
        sort_by: str = "Sales",
    ) -> pd.DataFrame:
        if not self.require_data():
            return pd.DataFrame()
        assert self.data is not None

        df = self.data.copy()
        if product:
            df = df[df["Product"].str.contains(product, case=False, na=False)]
        if region:
            df = df[df["Region"].str.lower() == region.lower()]
        if sort_by in df.columns:
            df = df.sort_values(by=sort_by, ascending=False)

        print(f"\n== Search / Filter / Sort Results (n={len(df)} rows) ==")
        print(df.head(8).to_string())
        return df

    def aggregate_functions(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        if not self.require_data():
            return pd.DataFrame(), pd.DataFrame()
        assert self.data is not None

        region_agg = (
            self.data.groupby("Region", as_index=False)
            .agg(
                Transactions=("SalesID", "count"),
                TotalSales=("Sales", "sum"),
                AvgSales=("Sales", "mean"),
                TotalProfit=("Profit", "sum"),
                AvgProfit=("Profit", "mean"),
                TotalUnits=("Quantity", "sum"),
            )
            .sort_values("TotalSales", ascending=False)
            .reset_index(drop=True)
        )

        # groupby + transform demonstration
        df_t = self.data.copy()
        df_t["RegionTotalSales"] = df_t.groupby("Region")["Sales"].transform("sum")
        df_t["PctOfRegionSales"] = (df_t["Sales"] / df_t["RegionTotalSales"]) * 100.0

        print("\n== Aggregating Functions (sum, mean, count, groupby & transform) ==")
        print(region_agg.round(2).to_string(index=False))
        print("\nTransform Preview (Each order's % share of its Region):")
        print(
            df_t[["SalesID", "Region", "Product", "Sales", "RegionTotalSales", "PctOfRegionSales"]]
            .head(5)
            .round(2)
            .to_string(index=False)
        )
        return region_agg, df_t

    def create_pivot_table(self) -> pd.DataFrame:
        if not self.require_data():
            return pd.DataFrame()
        assert self.data is not None

        pivot = pd.pivot_table(
            self.data,
            index="Region",
            columns="Year",
            values="Sales",
            aggfunc="sum",
            fill_value=0.0,
            margins=True,
            margins_name="Grand Total",
        )
        # Re-index & alter column labels for clearer executive reporting
        ordered_regions = [r for r in ["West Coast", "North", "South", "East", "Central", "Grand Total"] if r in pivot.index]
        pivot = pivot.reindex(ordered_regions)
        pivot.columns = [f"FY {c}" if str(c).isdigit() else str(c) for c in pivot.columns]

        print("\n== Pivot Table: Total Sales by Region & Year (Re-indexed & Relabeled) ==")
        print(pivot.round(2).to_string())
        return pivot

    # ---------------- Option 3: Perform DataFrame Operations Submenu ----------------
    def dataframe_operations_menu(self) -> None:
        if not self.require_data():
            return
        print("\n== Perform DataFrame Operations ==")
        print("1. NumPy Array Creation, Indexing & Slicing")
        print("2. Element-Wise Mathematical Operations")
        print("3. Combine (concat / merge / join / +) & Split DataFrames")
        print("4. Search, Filter & Sort Data")
        print("5. Aggregations (groupby & transform)")
        print("6. Create Pivot Table & Re-index Labels")
        sub = input("Enter your choice: ").strip()

        if sub == "1":
            self.numpy_array_operations()
        elif sub == "2":
            self.mathematical_operations()
        elif sub == "3":
            self.combine_and_split_data()
        elif sub == "4":
            prod = input("Enter product keyword to search (blank for all): ").strip() or None
            reg = input("Enter region to filter (blank for all): ").strip() or None
            sort_col = input("Sort descending by column [Sales]: ").strip() or "Sales"
            self.search_sort_filter(product=prod, region=reg, sort_by=sort_col)
        elif sub == "5":
            self.aggregate_functions()
        elif sub == "6":
            self.create_pivot_table()
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

    # ---------------- Option 4: Handle Missing Data ----------------
    def handle_missing_data(self, choice: Optional[str] = None, fill_value: Optional[float] = None) -> None:
        if not self.require_data():
            return
        assert self.data is not None

        if choice is None:
            print("\n== Handle Missing Data ==")
            print("1. Display rows with missing values")
            print("2. Fill missing values with mean")
            print("3. Drop rows with missing values")
            print("4. Replace missing values with a specific value")
            choice = input("Enter your choice: ").strip()

        missing_rows = self.data[self.data.isna().any(axis=1)]
        if choice == "1":
            if missing_rows.empty:
                print("No missing values found in the dataset!")
            else:
                print(f"Found {len(missing_rows)} row(s) with missing values:")
                print(missing_rows.to_string())
        elif choice == "2":
            num_cols = self.data.select_dtypes(include=[np.number]).columns
            for col in num_cols:
                if self.data[col].isna().any():
                    mean_val = float(self.data[col].mean())
                    count = int(self.data[col].isna().sum())
                    self.data[col] = self.data[col].fillna(mean_val)
                    print(f"Filled {count} missing value(s) in '{col}' with mean ({mean_val:,.2f}).")
            if self.data.isna().sum().sum() == 0:
                print("All numeric missing values filled with column means!")
        elif choice == "3":
            before = len(self.data)
            self.data = self.data.dropna().reset_index(drop=True)
            print(f"Dropped {before - len(self.data)} row(s) containing missing values. Remaining: {len(self.data)} rows.")
        elif choice == "4":
            if fill_value is None:
                raw_val = input("Enter numeric value to replace missing numeric cells: ").strip()
                try:
                    fill_value = float(raw_val)
                except ValueError:
                    print("Invalid number entered. Operation cancelled.")
                    return
            num_cols = self.data.select_dtypes(include=[np.number]).columns
            self.data[num_cols] = self.data[num_cols].fillna(fill_value)
            print(f"Replaced remaining missing numeric values with {fill_value}.")
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

    # ---------------- Option 5: Statistical Analysis ----------------
    def statistical_analysis(self) -> Dict[str, pd.DataFrame | pd.Series]:
        if not self.require_data():
            return {}
        assert self.data is not None

        num_cols = [c for c in ["Quantity", "Sales", "Profit"] if c in self.data.columns]
        num_df = self.data[num_cols]

        desc = num_df.describe()
        std_vals = num_df.std()
        var_vals = num_df.var()
        quantiles = num_df.quantile([0.25, 0.50, 0.75, 0.90])
        corr = num_df.corr()

        print("\n== Descriptive Statistics & Distribution Metrics ==")
        print("\n--- describe() ---")
        print(desc.round(2).to_string())
        print("\n--- Standard Deviation (std) ---")
        print(std_vals.round(2).to_string())
        print("\n--- Variance (var) ---")
        print(var_vals.round(2).to_string())
        print("\n--- Quantiles (25%, 50%, 75%, 90%) ---")
        print(quantiles.round(2).to_string())
        print("\n--- Correlation Matrix ---")
        print(corr.round(3).to_string())
        return {
            "describe": desc,
            "std": std_vals,
            "var": var_vals,
            "quantiles": quantiles,
            "corr": corr,
        }

    # ---------------- Option 6: Visualizations (Matplotlib & Seaborn) ----------------
    def _build_bar_plot(self) -> plt.Figure:
        assert self.data is not None
        reg_sales = self.data.groupby("Region")["Sales"].sum().sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(9, 5.4))
        colors = ["#1d4ed8", "#2563eb", "#3b82f6", "#60a5fa", "#93c5fd"]
        bars = ax.bar(reg_sales.index, reg_sales.values, color=colors[: len(reg_sales)], edgecolor="#1e293b", linewidth=0.6)
        ax.set_title("Total Sales by Region (2022–2024)", fontsize=13.5, fontweight="bold", pad=12)
        ax.set_xlabel("Region", fontweight="bold")
        ax.set_ylabel("Total Sales ($)", fontweight="bold")
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
        for rect in bars:
            h = rect.get_height()
            ax.text(rect.get_x() + rect.get_width() / 2, h + reg_sales.max() * 0.015, f"${h:,.0f}", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
        ax.set_ylim(0, reg_sales.max() * 1.15)
        plt.tight_layout()
        return fig

    def _build_line_plot(self) -> plt.Figure:
        assert self.data is not None
        df = self.data.copy()
        df["YearMonth"] = pd.to_datetime(df["Date"]).dt.to_period("M").dt.to_timestamp()
        monthly = df.groupby("YearMonth", as_index=False)[["Sales", "Profit"]].sum().sort_values("YearMonth")
        fig, ax = plt.subplots(figsize=(10.5, 5.4))
        ax.plot(monthly["YearMonth"], monthly["Sales"], marker="o", linewidth=2.2, color="#2563eb", label="Monthly Sales")
        ax.plot(monthly["YearMonth"], monthly["Profit"], marker="s", linewidth=2.0, linestyle="--", color="#16a34a", label="Monthly Profit")
        ax.set_title("Monthly Sales & Profit Trend (2022–2024)", fontsize=13.5, fontweight="bold", pad=12)
        ax.set_xlabel("Month", fontweight="bold")
        ax.set_ylabel("Amount ($)", fontweight="bold")
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
        ax.legend(loc="upper left", frameon=True)
        fig.autofmt_xdate()
        plt.tight_layout()
        return fig

    def _build_scatter_plot(self, x_col: str = "Sales", y_col: str = "Profit") -> plt.Figure:
        assert self.data is not None
        if x_col not in self.data.columns or y_col not in self.data.columns:
            print(f"Column(s) not found. Falling back to Sales vs Profit.")
            x_col, y_col = "Sales", "Profit"
        fig, ax = plt.subplots(figsize=(9, 5.6))
        regions = sorted(self.data["Region"].dropna().unique())
        palette = sns.color_palette("Set2", len(regions))
        for reg, color in zip(regions, palette):
            sub = self.data[self.data["Region"] == reg]
            ax.scatter(sub[x_col], sub[y_col], label=reg, color=color, alpha=0.82, edgecolors="#1e293b", linewidth=0.4, s=55)
        ax.set_title(f"Scatter Plot: {x_col} vs {y_col} by Region", fontsize=13.5, fontweight="bold", pad=12)
        ax.set_xlabel(x_col, fontweight="bold")
        ax.set_ylabel(y_col, fontweight="bold")
        ax.legend(title="Region", frameon=True)
        plt.tight_layout()
        return fig

    def _build_pie_chart(self) -> plt.Figure:
        assert self.data is not None
        cat_sales = self.data.groupby("Category")["Sales"].sum().sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(8, 6))
        colors = ["#2563eb", "#f59e0b", "#10b981", "#ef4444"]
        wedges, texts, autotexts = ax.pie(
            cat_sales.values,
            labels=cat_sales.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=colors[: len(cat_sales)],
            explode=[0.04] + [0.0] * (len(cat_sales) - 1),
            shadow=True,
            textprops={"fontsize": 10.5, "fontweight": "bold"},
        )
        for at in autotexts:
            at.set_color("white")
        ax.set_title("Share of Total Sales by Product Category", fontsize=13.5, fontweight="bold", pad=14)
        ax.legend(
            wedges,
            [f"{cat}: ${val:,.0f}" for cat, val in cat_sales.items()],
            title="Category Totals",
            loc="lower right",
            bbox_to_anchor=(1.22, 0.02),
            frameon=True,
        )
        plt.tight_layout()
        return fig

    def _build_histogram(self) -> plt.Figure:
        assert self.data is not None
        sales = self.data["Sales"].dropna()
        fig, ax = plt.subplots(figsize=(9, 5.4))
        ax.hist(sales, bins=18, color="#0ea5e9", alpha=0.78, edgecolor="#0f172a", label="Sales Frequency")
        ax.axvline(sales.mean(), color="#dc2626", linestyle="--", linewidth=2.0, label=f"Mean: ${sales.mean():,.0f}")
        ax.axvline(sales.median(), color="#16a34a", linestyle=":", linewidth=2.0, label=f"Median: ${sales.median():,.0f}")
        ax.set_title("Distribution of Order Sales", fontsize=13.5, fontweight="bold", pad=12)
        ax.set_xlabel("Order Sales ($)", fontweight="bold")
        ax.set_ylabel("Number of Transactions", fontweight="bold")
        ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
        ax.legend(frameon=True)
        plt.tight_layout()
        return fig

    def _build_stack_plot(self) -> plt.Figure:
        assert self.data is not None
        df = self.data.copy()
        df["Quarter"] = pd.to_datetime(df["Date"]).dt.to_period("Q").astype(str)
        pivot = df.pivot_table(index="Quarter", columns="Region", values="Sales", aggfunc="sum", fill_value=0)
        ordered_cols = [c for c in ["West Coast", "North", "South", "East", "Central"] if c in pivot.columns]
        pivot = pivot[ordered_cols]

        fig, ax = plt.subplots(figsize=(11, 5.8))
        colors = ["#2563eb", "#16a34a", "#f59e0b", "#8b5cf6", "#ef4444"]
        x = np.arange(len(pivot.index))
        ax.stackplot(x, pivot.T.values, labels=pivot.columns, colors=colors[: len(pivot.columns)], alpha=0.84)
        ax.set_xticks(x)
        ax.set_xticklabels(pivot.index, rotation=35, ha="right")
        ax.set_title("Quarterly Regional Sales Contribution (Stack Plot)", fontsize=13.5, fontweight="bold", pad=12)
        ax.set_xlabel("Quarter", fontweight="bold")
        ax.set_ylabel("Sales ($)", fontweight="bold")
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v/1000:,.0f}K"))
        ax.legend(loc="upper left", title="Region", ncol=3, frameon=True)
        plt.tight_layout()
        return fig

    def _build_subplots_dashboard(self) -> plt.Figure:
        assert self.data is not None
        fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2))

        # 1. Sales by Region
        reg_sales = self.data.groupby("Region")["Sales"].sum().sort_values(ascending=False)
        axes[0, 0].bar(reg_sales.index, reg_sales.values, color="#2563eb", edgecolor="#1e293b", linewidth=0.5)
        axes[0, 0].set_title("Total Sales by Region", fontweight="bold")
        axes[0, 0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
        axes[0, 0].tick_params(axis="x", rotation=18)

        # 2. Yearly Sales vs Profit
        yr = self.data.groupby("Year")[["Sales", "Profit"]].sum()
        x_yr = np.arange(len(yr.index))
        axes[0, 1].bar(x_yr - 0.18, yr["Sales"], width=0.36, color="#0ea5e9", label="Sales")
        axes[0, 1].bar(x_yr + 0.18, yr["Profit"], width=0.36, color="#16a34a", label="Profit")
        axes[0, 1].set_xticks(x_yr)
        axes[0, 1].set_xticklabels([str(y) for y in yr.index])
        axes[0, 1].set_title("Annual Sales vs Profit", fontweight="bold")
        axes[0, 1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
        axes[0, 1].legend(frameon=True)

        # 3. Top Products by Total Sales
        prod_sales = self.data.groupby("Product")["Sales"].sum().sort_values(ascending=True)
        axes[1, 0].barh(prod_sales.index, prod_sales.values, color="#f59e0b", edgecolor="#1e293b", linewidth=0.5)
        axes[1, 0].set_title("Total Sales by Product", fontweight="bold")
        axes[1, 0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))

        # 4. Sales Histogram
        axes[1, 1].hist(self.data["Sales"].dropna(), bins=15, color="#8b5cf6", alpha=0.8, edgecolor="#0f172a")
        axes[1, 1].set_title("Order Sales Distribution", fontweight="bold")
        axes[1, 1].set_xlabel("Sales ($)")
        axes[1, 1].set_ylabel("Frequency")
        axes[1, 1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))

        fig.suptitle("PR 09 Visualizer — Matplotlib Multi-Panel Sales Dashboard", fontsize=15, fontweight="bold", y=0.99)
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        return fig

    def _build_seaborn_dashboard(self) -> plt.Figure:
        assert self.data is not None
        fig, axes = plt.subplots(2, 2, figsize=(14, 9.5))

        # 1. Boxplot of Sales by Region
        reg_order = self.data.groupby("Region")["Sales"].median().sort_values(ascending=False).index.tolist()
        sns.boxplot(data=self.data, x="Region", y="Sales", order=reg_order, hue="Region", hue_order=reg_order, palette="Blues_d", legend=False, ax=axes[0, 0])
        axes[0, 0].set_title("Sales Distribution by Region (Boxplot)", fontweight="bold")
        axes[0, 0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
        axes[0, 0].tick_params(axis="x", rotation=15)

        # 2. Violin plot of Profit by Category
        sns.violinplot(data=self.data, x="Category", y="Profit", hue="Category", palette="Set2", legend=False, inner="quartile", ax=axes[0, 1])
        axes[0, 1].set_title("Profit Density by Category (Violin Plot)", fontweight="bold")
        axes[0, 1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.1f}K"))

        # 3. Correlation Heatmap
        num_cols = [c for c in ["Quantity", "Sales", "Profit", "UnitPrice", "ProfitMarginPct"] if c in self.data.columns]
        corr = self.data[num_cols].corr()
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, center=0, square=True, linewidths=0.6, ax=axes[1, 0])
        axes[1, 0].set_title("Feature Correlation Heatmap", fontweight="bold")
        axes[1, 0].tick_params(axis="x", rotation=25)

        # 4. Regression Plot: Sales vs Profit
        sns.regplot(data=self.data, x="Sales", y="Profit", scatter_kws={"alpha": 0.65, "s": 42, "color": "#2563eb"}, line_kws={"color": "#dc2626", "linewidth": 2.0}, ax=axes[1, 1])
        axes[1, 1].set_title("Linear Relationship: Sales vs Profit (Regression)", fontweight="bold")
        axes[1, 1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
        axes[1, 1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.1f}K"))

        fig.suptitle("PR 09 Visualizer — Seaborn Statistical Visualizations", fontsize=15, fontweight="bold", y=0.99)
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        return fig

    def visualize_data(
        self,
        chart_choice: Optional[str] = None,
        x_col: Optional[str] = None,
        y_col: Optional[str] = None,
        show_plot: bool = True,
    ) -> Optional[plt.Figure]:
        if not self.require_data():
            return None

        if chart_choice is None:
            print("\n== Data Visualization ==")
            print("1. Bar Plot (Total Sales by Region)")
            print("2. Line Plot (Monthly Sales & Profit Trend)")
            print("3. Scatter Plot")
            print("4. Pie Chart (Sales Share by Category)")
            print("5. Histogram (Distribution of Sales)")
            print("6. Stack Plot (Quarterly Regional Sales)")
            print("7. Subplots Dashboard (2x2 Matplotlib)")
            print("8. Seaborn Advanced Analysis (Box, Violin, Heatmap, Regplot)")
            chart_choice = input("Enter your choice: ").strip()

        builders = {
            "1": ("Bar plot", self._build_bar_plot),
            "2": ("Line plot", self._build_line_plot),
            "4": ("Pie chart", self._build_pie_chart),
            "5": ("Histogram", self._build_histogram),
            "6": ("Stack plot", self._build_stack_plot),
            "7": ("Subplots dashboard", self._build_subplots_dashboard),
            "8": ("Seaborn advanced dashboard", self._build_seaborn_dashboard),
        }

        if chart_choice == "3":
            print("\n== Scatter Plot ==")
            if x_col is None:
                x_col = input("Enter x-axis column name [Sales]: ").strip() or "Sales"
            if y_col is None:
                y_col = input("Enter y-axis column name [Profit]: ").strip() or "Profit"
            print("Generating scatter plot...")
            fig = self._build_scatter_plot(x_col, y_col)
            label = "Scatter plot"
        elif chart_choice in builders:
            label, fn = builders[chart_choice]
            print(f"Generating {label.lower()}...")
            fig = fn()
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")
            return None

        self.last_figure = fig
        if show_plot and matplotlib.get_backend().lower() != "agg":
            plt.show()
        print(f"{label} displayed successfully!")
        return fig

    # ---------------- Option 7: Save Visualization ----------------
    def save_visualization(self, filename: Optional[str] = None) -> Optional[Path]:
        if self.last_figure is None:
            print("No visualization generated yet! Please create a chart in Option 6 first.")
            return None

        print("\n== Save Visualization ==")
        if filename is None:
            filename = input("Enter file name to save the plot (e.g., scatter_plot.png): ").strip()
        if not filename:
            print("Save cancelled: empty file name.")
            return None

        target = Path(filename)
        if not target.suffix:
            target = target.with_suffix(".png")
        if not target.is_absolute() and target.parent == Path("."):
            CHARTS_DIR.mkdir(parents=True, exist_ok=True)
            out_path = CHARTS_DIR / target.name
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            out_path = target

        self.last_figure.savefig(out_path, dpi=200, bbox_inches="tight")
        print(f"Visualization saved as {filename} successfully! ({out_path})")
        return out_path


def run_demo_mode() -> int:
    """Headless automated run demonstrating all features and saving all 8 PNG charts."""
    matplotlib.use("Agg")
    print("=" * 72)
    print(" PR 09: VISUALIZER — AUTOMATED FULL DEMO MODE")
    print("=" * 72)

    analyzer = SalesDataAnalyzer(DEFAULT_SALES_CSV)
    print(analyzer)

    print("\n--- Explore (head 5) ---")
    analyzer.explore_data("1")

    print("\n--- Handle Missing Data ---")
    analyzer.handle_missing_data("1")
    analyzer.handle_missing_data("2")

    analyzer.numpy_array_operations()
    analyzer.mathematical_operations()
    analyzer.combine_and_split_data()
    analyzer.search_sort_filter(region="West Coast", sort_by="Sales")
    analyzer.aggregate_functions()
    analyzer.create_pivot_table()
    analyzer.statistical_analysis()

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    chart_specs: List[Tuple[str, str]] = [
        ("1", "01_bar_sales_by_region.png"),
        ("2", "02_line_monthly_sales_profit.png"),
        ("3", "03_scatter_sales_vs_profit.png"),
        ("4", "04_pie_sales_by_category.png"),
        ("5", "05_histogram_sales_distribution.png"),
        ("6", "06_stackplot_regional_sales_over_time.png"),
        ("7", "07_matplotlib_subplots_dashboard.png"),
        ("8", "08_seaborn_advanced_analysis.png"),
    ]

    print("\n--- Generating & Saving All 8 Charts ---")
    for choice, fname in chart_specs:
        fig = analyzer.visualize_data(
            chart_choice=choice,
            x_col="Sales",
            y_col="Profit",
            show_plot=False,
        )
        if fig is not None:
            out_path = CHARTS_DIR / fname
            fig.savefig(out_path, dpi=200, bbox_inches="tight")
            plt.close(fig)
            print(f"  [SAVED] {out_path}")

    print("\nDemo completed successfully!")
    return 0


def run_interactive_menu() -> int:
    """Launch the interactive console menu matching the PR 09 specification."""
    analyzer = SalesDataAnalyzer()

    while True:
        print("\n========== Data Analysis & Visualization Program ==========")
        print("Please select an option:")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")
        print("===========================================================")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n== Load Dataset ==")
            path = input("Enter the path of the dataset (CSV file): ").strip() or "data/sales_data.csv"
            analyzer.load_data(path)
        elif choice == "2":
            analyzer.explore_data()
        elif choice == "3":
            analyzer.dataframe_operations_menu()
        elif choice == "4":
            analyzer.handle_missing_data()
        elif choice == "5":
            analyzer.statistical_analysis()
        elif choice == "6":
            analyzer.visualize_data()
        elif choice == "7":
            analyzer.save_visualization()
        elif choice == "8":
            print("\nExiting the program. Goodbye!")
            return 0
        else:
            print("Invalid option. Please select a number between 1 and 8.")


def main() -> int:
    parser = argparse.ArgumentParser(description="PR 09: Visualizer — Sales Data Analysis & Visualization")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run headless end-to-end demo and save all 8 PNG charts.",
    )
    args = parser.parse_args()
    if args.demo:
        return run_demo_mode()
    return run_interactive_menu()


if __name__ == "__main__":
    raise SystemExit(main())

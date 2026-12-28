# PR 09: Visualizer — Pandas Analyzer & Data Visualization

A comprehensive, object-oriented Python sales data analysis and visualization application developed for **Red & White Skill Education — PR. 9 Visualizer**.

Combines **Pandas**, **NumPy**, **Matplotlib**, and **Seaborn** inside a clean menu-driven CLI (`pr09_visualizer.py`) and an executed storytelling **Jupyter Notebook** (`notebooks/PR09_visualizer.ipynb`).

---

## Project Objectives

- Encapsulate data loading, cleaning, manipulation, statistical analysis, and visualization inside a modular OOP hierarchy (`BaseDataAnalyzer` → `SalesDataAnalyzer`).
- Demonstrate NumPy array indexing/slicing, element-wise math, DataFrame combining (`concat`, `merge`, `join`, `+` operator overloading) & splitting, search/sort/filter, `groupby` + `transform`, pivot tables, and descriptive statistics.
- Generate and save both **Matplotlib** (Bar, Line, Scatter, Pie, Histogram, Stack Plot, 2×2 Subplots) and **Seaborn** (Boxplot, Violin plot, Correlation Heatmap, Regression plot) visualizations.

---

## Requirements Coverage Checklist

| Requirement | Implementation in `PR09` |
|---|---|
| **OOP (`SalesDataAnalyzer`)** | `BaseDataAnalyzer` → `SalesDataAnalyzer` with `super()`, overridden `summary()`, and operator overloading (`__len__`, `__add__`, `__str__`, `__repr__`). |
| **A. NumPy Arrays** | Converts `Quantity`, `Sales`, `Profit` columns into `(180, 3)` NumPy arrays; demonstrates 1D/2D indexing, slicing (`[:5]`, `[-5:]`, `[::30]`), and boolean filtering (`Sales > $5,000`). |
| **B. Math, Combine & Split** | Element-wise `UnitPrice`, `ProfitMarginPct`, `NetProfitAfterTax`; `pd.concat` (and `part_a + part_b`), `pd.merge` with `region_targets.csv`, `DataFrame.join`, and splitting by `Region`. |
| **C. Search, Sort, Filter & Aggregations** | Product/region search & filtering, descending sort, `sum()`/`mean()`/`count()`, `groupby('Region')`, and `transform('sum')` regional revenue share. |
| **D. Statistical Functions** | `describe()`, `std()`, `var()`, `quantile([0.25, 0.50, 0.75, 0.90])`, and correlation matrix. |
| **Advanced Operations** | Multi-year `pivot_table()` with margins, explicit row re-indexing, and relabeled fiscal-year headers (`FY 2022`–`FY 2024`). |
| **E. Matplotlib Charts** | Bar Plot, Line Plot, Scatter Plot, Pie Chart, Histogram, Stack Plot, 2×2 Subplots Dashboard, with titles, labels, legends, and PNG/JPEG export. |
| **F. Seaborn Charts** | Boxplot (Sales by Region), Violin Plot (Profit by Category), Correlation Heatmap, and Linear Regression Plot (Sales vs. Profit). |
| **Menu-Driven UI (1–8)** | Interactive console menu matching the PR 09 specification (`Load Dataset` → `Explore` → `Operations` → `Missing Data` → `Statistics` → `Visualize` → `Save` → `Exit`). |

---

## Project Structure

```text
PR09/
├── data/
│   ├── sales_data.csv                               # 180-row multi-year sales dataset (2022–2024)
│   └── region_targets.csv                           # Companion regional targets table for merge/join
├── notebooks/
│   └── PR09_visualizer.ipynb                        # Executed Jupyter Notebook with full analysis & charts
├── outputs/
│   └── charts/                                      # 8 high-DPI PNG charts (200 DPI)
│       ├── 01_bar_sales_by_region.png
│       ├── 02_line_monthly_sales_profit.png
│       ├── 03_scatter_sales_vs_profit.png
│       ├── 04_pie_sales_by_category.png
│       ├── 05_histogram_sales_distribution.png
│       ├── 06_stackplot_regional_sales_over_time.png
│       ├── 07_matplotlib_subplots_dashboard.png
│       └── 08_seaborn_advanced_analysis.png
├── pr09_visualizer.py                               # OOP menu-driven Python program + --demo mode
├── requirements.txt                                 # Python library dependencies
└── README.md                                        # Project documentation
```

---

## Dataset Details & Assumptions

- **Primary Dataset (`data/sales_data.csv`):** Deterministic synthetic multi-year retail dataset (`seed=42`) with **180 transactions** (`SalesID` 101–280) spanning **January 2022 to December 2024** across **5 regions** (`North`, `South`, `East`, `West Coast`, `Central`), **3 categories** (`Electronics`, `Accessories`, `Office`), and **8 products** (`Laptop`, `Smartphone`, `Tablet`, `Smartwatch`, `Monitor`, `Headphones`, `Keyboard`, `Printer`).
- **Intentional Missing Data:** Includes **6 missing cells** (`3` in `Sales`, `3` in `Profit`) to demonstrate Option 4 (*Handle Missing Data*: inspect missing rows, mean imputation, drop rows, or custom replacement).
- **Companion Table (`data/region_targets.csv`):** Regional annual targets and regional managers used to demonstrate `pd.merge()`.
- **Assumptions:**
  - In automated/demo analysis, missing numeric cells are imputed with each column's arithmetic mean (`Sales`: `$3,207.28`; `Profit`: `$702.27`) to retain all 180 monthly regional observations.
  - `NetProfitAfterTax` uses an illustrative flat **15% tax rate** (`Profit * 0.85`).

---

## Key Analytical Findings (After Mean Imputation)

### Regional Summary (`n = 180` Transactions, 2022–2024)

| Region | Transactions | Total Sales ($) | Avg. Order ($) | Total Profit ($) | Avg. Profit ($) | Total Units |
|---|---:|---:|---:|---:|---:|---:|
| **East** | 36 | 138,526.23 | 3,847.95 | 30,037.71 | 834.38 | 342 |
| **North** | 36 | 130,631.36 | 3,628.65 | 28,227.81 | 784.11 | 314 |
| **West Coast** | 36 | 108,642.06 | 3,017.83 | 25,336.36 | 703.79 | 254 |
| **Central** | 36 | 102,781.68 | 2,855.05 | 21,875.37 | 607.65 | 291 |
| **South** | 36 | 96,729.02 | 2,686.92 | 20,932.07 | 581.45 | 285 |
| **Grand Total** | **180** | **577,310.35** | **3,207.28** | **126,409.32** | **702.27** | **1,486** |

### Annual Pivot Summary

| Region | FY 2022 ($) | FY 2023 ($) | FY 2024 ($) | Grand Total ($) |
|---|---:|---:|---:|---:|
| West Coast | 35,840.68 | 30,852.68 | 41,948.70 | 108,642.06 |
| North | 58,666.10 | 37,888.29 | 34,076.97 | 130,631.36 |
| South | 27,861.99 | 23,865.57 | 45,001.46 | 96,729.02 |
| East | 45,212.86 | 39,283.23 | 54,030.14 | 138,526.23 |
| Central | 18,829.34 | 48,401.40 | 35,550.94 | 102,781.68 |
| **Grand Total** | **186,410.97** | **180,291.17** | **210,608.21** | **577,310.35** |

### Distribution & Correlation Highlights
- **Order Sales:** Mean = `$3,207.28`, Median = `$2,160.84`, Std = `$3,028.17`, Min = `$226.13`, Max = `$15,111.06`, 90th Percentile = `$7,597.62`.
- **Order Profit:** Mean = `$702.27`, Median = `$531.74`, Std = `$580.13`, Max = `$2,937.72`.
- **Sales–Profit Correlation:** `r = 0.976` (very strong positive linear scaling across all regions).
- **High-Value Orders:** `34` transactions exceeded `$5,000` in single-order sales.

---

## Visual Gallery

### 1. Bar Plot — Total Sales by Region (Matplotlib)
![Total Sales by Region](outputs/charts/01_bar_sales_by_region.png)

### 2. Line Plot — Monthly Sales & Profit Trend (Matplotlib)
![Monthly Sales and Profit Trend](outputs/charts/02_line_monthly_sales_profit.png)

### 3. Scatter Plot — Sales vs. Profit by Region (Matplotlib)
![Scatter Plot Sales vs Profit](outputs/charts/03_scatter_sales_vs_profit.png)

### 4. Pie Chart — Sales Share by Product Category (Matplotlib)
![Pie Chart Sales by Category](outputs/charts/04_pie_sales_by_category.png)

### 5. Histogram — Order Sales Distribution (Matplotlib)
![Histogram Sales Distribution](outputs/charts/05_histogram_sales_distribution.png)

### 6. Stack Plot — Quarterly Regional Sales Contribution (Matplotlib)
![Stack Plot Regional Sales](outputs/charts/06_stackplot_regional_sales_over_time.png)

### 7. Multi-Panel Subplots Dashboard (Matplotlib 2×2)
![Matplotlib Subplots Dashboard](outputs/charts/07_matplotlib_subplots_dashboard.png)

### 8. Advanced Statistical Visualizations (Seaborn 2×2)
![Seaborn Advanced Visualizations](outputs/charts/08_seaborn_advanced_analysis.png)

---

## Example Console Interaction

```text
========== Data Analysis & Visualization Program ==========
Please select an option:
1. Load Dataset
2. Explore Data
3. Perform DataFrame Operations
4. Handle Missing Data
5. Generate Descriptive Statistics
6. Data Visualization
7. Save Visualization
8. Exit
===========================================================
Enter your choice: 1

== Load Dataset ==
Enter the path of the dataset (CSV file): data/sales_data.csv
Dataset loaded successfully!

Enter your choice: 6

== Data Visualization ==
1. Bar Plot (Total Sales by Region)
2. Line Plot (Monthly Sales & Profit Trend)
3. Scatter Plot
4. Pie Chart (Sales Share by Category)
5. Histogram (Distribution of Sales)
6. Stack Plot (Quarterly Regional Sales)
7. Subplots Dashboard (2x2 Matplotlib)
8. Seaborn Advanced Analysis (Box, Violin, Heatmap, Regplot)
Enter your choice: 3

== Scatter Plot ==
Enter x-axis column name [Sales]: Sales
Enter y-axis column name [Profit]: Profit
Generating scatter plot...
Scatter plot displayed successfully!

Enter your choice: 7

== Save Visualization ==
Enter file name to save the plot (e.g., scatter_plot.png): scatter_plot.png
Visualization saved as scatter_plot.png successfully!

Enter your choice: 8

Exiting the program. Goodbye!
```

---

## How to Run

### 1. Install Dependencies

```bash
pip install -r PR09/requirements.txt
```

### 2. Run Interactive Menu Program

```bash
python PR09/pr09_visualizer.py
```

### 3. Run Automated Full Demo (Regenerates All 8 Charts)

```bash
python PR09/pr09_visualizer.py --demo
```

### 4. Open Executed Jupyter Notebook

```bash
jupyter notebook PR09/notebooks/PR09_visualizer.ipynb
```

---

## Author

- **GitHub:** [@kunj848](https://github.com/kunj848)
- **Coursework:** Red & White Skill Education — Python Practical Project (`PR 09`)

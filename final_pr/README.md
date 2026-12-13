# Stock Market Analysis

A small Python project that calculates summary statistics for a sample trading week and displays six stock-price charts in one dashboard.

## Features

- Calculates the mean, maximum, minimum, and standard deviation of the sample prices.
- Displays a line chart, bar chart, pie chart, scatter plot, histogram, and 3-day moving-average chart.
- Uses one 2-by-3 Matplotlib figure so all charts appear together.

## Requirements

- Python 3
- NumPy
- Matplotlib

Install the libraries with:

```bash
python -m pip install numpy matplotlib
```

## Run

From the repository root:

```bash
python final_pr/StockMarketanalysis.py
```

The script prints the summary statistics and opens the chart dashboard. The prices in the script are sample data, not live market data.

## Sample Data

| Day | Price |
|---|---:|
| Monday | 150 |
| Tuesday | 152 |
| Wednesday | 148 |
| Thursday | 155 |
| Friday | 160 |

The 3-day moving average is shown against the day each rolling window ends.

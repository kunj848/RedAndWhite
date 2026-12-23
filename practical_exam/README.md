# Personal Fitness Tracker Dashboard

This is a Python console project for tracking daily workouts, checking basic fitness stats, and plotting charts from the saved data. I built it using OOP (`FitnessTracker` class), NumPy, Pandas, Matplotlib, and Seaborn.

## What this project does

- Lets you add a new workout entry (activity type, duration in minutes, calories burned, and date) with input checks so invalid values like negative numbers or wrong dates are not saved.
- Reads data from `fitness_activities.csv`, cleans any broken or duplicate rows, and calculates `Calories per Minute`.
- Calculates total calories, total time, averages, daily average, improvement percentage, and weekly trends using NumPy and Pandas.
- Lets you filter records by activity name, date range, or both.
- Shows 4 charts using Matplotlib and Seaborn:
  1. Bar chart for total time spent on each activity
  2. Line graph for daily calories burned over time
  3. Pie chart for activity share (%)
  4. Heatmap showing correlation between duration and calories burned

## Files in this folder

- `fitness_tracker.py` - main Python program with the `FitnessTracker` class and menu
- `fitness_activities.csv` - sample workout data used for testing
- `README.md` - project info and setup steps

## CSV Columns

`fitness_activities.csv` has these 4 columns:

- Date (`YYYY-MM-DD`)
- Activity Type (Running, Yoga, Cycling, Swimming, Walking, Weight Training, etc.)
- Duration (Minutes)
- Calories Burned

## Requirements

Install the required Python libraries first:

```bash
pip install numpy pandas matplotlib seaborn
```

## How to run

Run the script from the project folder:

```bash
python fitness_tracker.py
```

After running, just pick an option from the menu (1 to 7) to add workouts, see the summary report, filter data, check grouped stats, or open the charts.

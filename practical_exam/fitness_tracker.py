import os
from datetime import date

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Common activities stored in a list (array)
ACTIVITIES = ["Running", "Yoga", "Cycling", "Swimming", "Walking", "Weight Training"]

ACTIVITY = "Activity Type"
MINUTES = "Duration (Minutes)"
CALORIES = "Calories Burned"
RATE = "Calories per Minute"
COLUMNS = ["Date", ACTIVITY, MINUTES, CALORIES]


def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number > 0:
                return number
        except ValueError:
            pass
        print("Enter a number greater than zero.")


def read_date(prompt):
    while True:
        text = input(prompt).strip()
        if not text:
            return None
        day = pd.to_datetime(text, format="%Y-%m-%d", errors="coerce")
        if pd.notna(day):
            return day
        print("Enter a valid date like 2026-03-05.")


def choose_activity():
    for number, name in enumerate(ACTIVITIES, start=1):
        print(f"{number}. {name}")
    print(f"{len(ACTIVITIES) + 1}. Other")

    while True:
        choice = input("Activity number: ").strip()
        if not choice.isdigit():
            print("Enter an activity number.")
            continue
        number = int(choice)
        if 1 <= number <= len(ACTIVITIES):
            return ACTIVITIES[number - 1]
        if number == len(ACTIVITIES) + 1:
            name = input("Activity name: ").strip()
            if name and not name.isdigit():
                return name.title()
            print("Enter a valid activity name.")
        else:
            print("Choose a number from the list.")


def duration_group(minutes):
    if minutes < 30:
        return "Short (<30 min)"
    if minutes <= 45:
        return "Medium (30-45 min)"
    return "Long (>45 min)"


class FitnessTracker:
    def __init__(self, csv_file="fitness_activities.csv"):
        self.file = csv_file
        self.df = self.load_data()

    # Load CSV file, clean invalid rows, and calculate Calories per Minute
    def load_data(self):
        if not os.path.exists(self.file) or os.path.getsize(self.file) == 0:
            return pd.DataFrame(columns=COLUMNS + [RATE])

        df = pd.read_csv(self.file)
        df.columns = df.columns.str.strip()
        for col in COLUMNS:
            if col not in df.columns:
                raise ValueError("Expected CSV columns: " + ", ".join(COLUMNS))

        df = df[COLUMNS].copy()
        df["Date"] = pd.to_datetime(df["Date"], format="%Y-%m-%d", errors="coerce")
        df[ACTIVITY] = df[ACTIVITY].astype(str).str.strip()
        for col in [MINUTES, CALORIES]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # Drop missing or non-positive rows
        df = df.dropna()
        df = df[(df[ACTIVITY] != "") & (df[MINUTES] > 0) & (df[CALORIES] > 0)]
        df = df.drop_duplicates().sort_values("Date")
        df[RATE] = (df[CALORIES] / df[MINUTES]).round(2)
        return df.reset_index(drop=True)

    # Validate and add a new fitness activity to the dataset
    def log_activity(self, activity_type, duration, calories, activity_date=None):
        if activity_date is None:
            activity_date = date.today()
        day = pd.to_datetime(activity_date, format="%Y-%m-%d", errors="coerce")

        if pd.isna(day) or not isinstance(activity_type, str):
            print("Check the date and activity name.")
            return False

        clean_activity = activity_type.strip()
        if clean_activity == "" or clean_activity.isdigit():
            print("Enter a valid activity name.")
            return False

        try:
            duration = float(duration)
            calories = float(calories)
        except (TypeError, ValueError):
            print("Duration and calories must be numbers.")
            return False

        if duration <= 0 or calories <= 0:
            print("Duration and calories must be greater than zero.")
            return False

        # Skip if the exact same session already exists
        if not self.df.empty:
            same = self.df[
                (self.df["Date"] == day)
                & (self.df[ACTIVITY] == clean_activity)
                & (self.df[MINUTES] == duration)
                & (self.df[CALORIES] == calories)
            ]
            if not same.empty:
                print("This session is already in the log.")
                return False

        entry = pd.DataFrame(
            [[day, clean_activity, duration, calories]],
            columns=COLUMNS,
        )
        if self.df.empty:
            save_df = entry.copy()
        else:
            save_df = pd.concat([self.df[COLUMNS], entry], ignore_index=True)

        save_df = save_df.sort_values("Date").reset_index(drop=True)
        save_df["Date"] = save_df["Date"].dt.strftime("%Y-%m-%d")
        save_df.to_csv(self.file, index=False)
        self.df = self.load_data()
        print("Activity saved.")
        return True

    # Calculate totals, averages, improvement %, frequency, and grouped stats
    def calculate_metrics(self):
        if self.df.empty:
            return None

        df = self.df
        minutes = np.array(df[MINUTES], dtype=float)
        calories = np.array(df[CALORIES], dtype=float)
        rates = np.array(df[RATE], dtype=float)

        # Group by date for daily totals
        by_date = df.groupby("Date").agg(
            Sessions=(ACTIVITY, "count"),
            Minutes=(MINUTES, "sum"),
            Calories=(CALORIES, "sum"),
        )
        daily_minutes = np.array(by_date["Minutes"], dtype=float)
        daily_calories = np.array(by_date["Calories"], dtype=float)

        # Compare second half vs first half daily average calories using NumPy
        if len(daily_calories) >= 2:
            mid = len(daily_calories) // 2
            first_avg = np.mean(daily_calories[:mid])
            second_avg = np.mean(daily_calories[mid:])
            improvement = ((second_avg - first_avg) / first_avg) * 100
        else:
            improvement = 0.0

        # Group by activity type
        by_activity = df.groupby(ACTIVITY).agg(
            Sessions=(ACTIVITY, "count"),
            Minutes=(MINUTES, "sum"),
            Calories=(CALORIES, "sum"),
        )
        by_activity["Share %"] = (by_activity["Sessions"] * 100 / len(df)).round(2)
        by_activity["Avg kcal/min"] = df.groupby(ACTIVITY)[RATE].mean().round(2)
        by_activity = by_activity.sort_values("Sessions", ascending=False)

        # Group by duration range
        dur_labels = df[MINUTES].apply(duration_group)
        dur_labels.name = "Duration"
        by_duration = df.groupby(dur_labels).agg(
            Sessions=(ACTIVITY, "count"),
            Minutes=(MINUTES, "sum"),
            Calories=(CALORIES, "sum"),
        )

        # Weekly trend (labeled by each week's Monday)
        week_start = df["Date"].dt.to_period("W").dt.start_time
        weekly = df.groupby(week_start).agg(
            Sessions=(ACTIVITY, "count"),
            Minutes=(MINUTES, "sum"),
            Calories=(CALORIES, "sum"),
        )
        weekly.index.name = "Week starting"
        weekly["Growth %"] = (weekly["Calories"].pct_change() * 100).round(2)

        return {
            "total_sessions": len(df),
            "active_days": len(by_date),
            "total_duration": round(float(np.sum(minutes)), 2),
            "total_calories": round(float(np.sum(calories)), 2),
            "avg_duration": round(float(np.mean(minutes)), 2),
            "avg_calories": round(float(np.mean(calories)), 2),
            "avg_cal_per_min": round(float(np.mean(rates)), 2),
            "min_calories": round(float(np.min(calories)), 2),
            "max_calories": round(float(np.max(calories)), 2),
            "daily_avg_duration": round(float(np.mean(daily_minutes)), 2),
            "daily_avg_calories": round(float(np.mean(daily_calories)), 2),
            "percentage_improvement": round(float(improvement), 2),
            "activity_frequency": df[ACTIVITY].value_counts(),
            "time_per_activity": df.groupby(ACTIVITY)[MINUTES].sum().sort_values(ascending=False),
            "by_activity": by_activity,
            "by_date": by_date,
            "by_duration": by_duration,
            "weekly_trends": weekly,
        }

    # Filter activities by dict, activity string, or (start_date, end_date) tuple
    def filter_activities(self, condition):
        if self.df.empty:
            return self.df.copy()

        result = self.df.copy()

        if isinstance(condition, str):
            target = condition.strip().lower()
            if target:
                result = result[result[ACTIVITY].str.lower() == target]
            return result.reset_index(drop=True)

        if isinstance(condition, (tuple, list)) and len(condition) == 2:
            if condition[0] is not None:
                start = pd.to_datetime(condition[0], format="%Y-%m-%d", errors="coerce")
                if pd.notna(start):
                    result = result[result["Date"] >= start]
            if condition[1] is not None:
                end = pd.to_datetime(condition[1], format="%Y-%m-%d", errors="coerce")
                if pd.notna(end):
                    result = result[result["Date"] <= end]
            return result.reset_index(drop=True)

        if isinstance(condition, dict):
            act = condition.get("activity_type", "")
            start = condition.get("start_date")
            end = condition.get("end_date")

            if act and str(act).strip() != "":
                target = str(act).strip().lower()
                result = result[result[ACTIVITY].str.lower() == target]

            if start is not None:
                start_dt = pd.to_datetime(start, format="%Y-%m-%d", errors="coerce")
                if pd.notna(start_dt):
                    result = result[result["Date"] >= start_dt]
            if end is not None:
                end_dt = pd.to_datetime(end, format="%Y-%m-%d", errors="coerce")
                if pd.notna(end_dt):
                    result = result[result["Date"] <= end_dt]
            return result.reset_index(drop=True)

        print("Unsupported filter condition.")
        return self.df.iloc[0:0].copy()

    # Print summary report for user review
    def generate_report(self):
        m = self.calculate_metrics()
        if m is None:
            print("Add an activity first.")
            return

        print("\nFITNESS REPORT")
        print(f"Dates: {self.df['Date'].min().date()} to {self.df['Date'].max().date()}")
        print(f"Sessions: {m['total_sessions']}    Active days: {m['active_days']}")
        print(f"Total: {m['total_duration']:.2f} minutes, {m['total_calories']:.2f} kcal")
        print(f"Per session: {m['avg_duration']:.2f} minutes, {m['avg_calories']:.2f} kcal")
        print(f"Mean rate: {m['avg_cal_per_min']:.2f} kcal/min")
        print(f"Lowest and highest session: {m['min_calories']:.1f} and {m['max_calories']:.1f} kcal")
        print(f"Per active day: {m['daily_avg_duration']:.2f} minutes, {m['daily_avg_calories']:.2f} kcal")
        print(f"Daily calorie improvement (2nd half vs 1st): {m['percentage_improvement']:+.2f}%")

        print("\nBy activity")
        print(m["by_activity"].to_string())
        print("\nBy duration")
        print(m["by_duration"].to_string())
        print("\nWeekly trends")
        print(m["weekly_trends"].to_string(na_rep="-"))

    # Plot one of the 4 required charts
    def plot_chart(self, choice, save_path=None):
        if self.df.empty:
            print("Add an activity first.")
            return False

        fig, ax = plt.subplots(figsize=(8, 5))

        if choice == "1":
            totals = self.df.groupby(ACTIVITY)[MINUTES].sum().sort_values()
            ax.barh(totals.index, totals.values, color="teal", label="Minutes")
            ax.set_title("Time Spent on Each Activity Type")
            ax.set_xlabel("Total Duration (Minutes)")
            ax.set_ylabel("Activity Type")
            ax.legend()

        elif choice == "2":
            daily = self.df.groupby("Date")[CALORIES].sum()
            avg_cal = float(np.mean(daily.values))
            ax.plot(daily.index, daily.values, marker="o", color="tomato", label="Daily Calories")
            ax.axhline(avg_cal, linestyle="--", color="steelblue", label=f"Daily Average ({avg_cal:.1f})")
            if len(daily) == 1:
                ax.set_xticks(daily.index)
            ax.set_title("Calories Burned Over Time")
            ax.set_xlabel("Date")
            ax.set_ylabel("Calories Burned")
            ax.tick_params(axis="x", rotation=30)
            ax.legend()

        elif choice == "3":
            counts = self.df[ACTIVITY].value_counts()
            wedges, texts, autotexts = ax.pie(
                counts.values,
                labels=counts.index,
                autopct="%.1f%%",
                startangle=90,
            )
            ax.set_title("Percentage Distribution of Activities")
            ax.legend(wedges, counts.index, title="Activities", loc="center left", bbox_to_anchor=(1, 0.5))

        elif choice == "4":
            values = self.df[[MINUTES, CALORIES]]
            if len(self.df) < 2:
                print("Add at least 2 activities to plot correlation heatmap.")
                plt.close(fig)
                return False
            corr = values.corr()
            if corr.isna().all().all():
                print("Add more varied activities to calculate correlation.")
                plt.close(fig)
                return False
            sns.heatmap(
                corr,
                annot=True,
                fmt=".2f",
                cmap="coolwarm",
                vmin=-1,
                vmax=1,
                ax=ax,
            )
            ax.set_title("Correlation: Duration vs Calories Burned")

        else:
            plt.close(fig)
            return False

        fig.tight_layout()
        if save_path:
            fig.savefig(save_path, dpi=150)
        else:
            plt.show()
        plt.close(fig)
        return True


def charts_menu(tracker):
    while True:
        print("\n--- Visualizations ---")
        print("1. Bar Chart - Time by Activity")
        print("2. Line Graph - Calories Over Time")
        print("3. Pie Chart - Activity Distribution")
        print("4. Heatmap - Duration vs Calories")
        print("5. Back")
        choice = input("Choose option (1-5): ").strip()

        if choice in ("1", "2", "3", "4"):
            tracker.plot_chart(choice)
        elif choice == "5":
            return
        else:
            print("Choose an option from 1 to 5.")


def filter_menu(tracker):
    print("Leave any filter blank to skip it.")
    activity = input("Activity type: ").strip()
    start = read_date("Start date (YYYY-MM-DD): ")
    end = read_date("End date (YYYY-MM-DD): ")
    if start is not None and end is not None and start > end:
        print("Start date must be on or before end date.")
        return

    condition = {
        "activity_type": activity,
        "start_date": start,
        "end_date": end,
    }
    result = tracker.filter_activities(condition)
    if result.empty:
        print("No matching activities found.")
    else:
        print(result.to_string(index=False))


def analysis_menu(tracker):
    m = tracker.calculate_metrics()
    if m is None:
        print("Add an activity first.")
        return

    print("\n--- Grouped Analysis ---")
    print("1. By Activity")
    print("2. By Date")
    print("3. By Duration")
    print("4. Weekly Trend")
    choice = input("Choose option (1-4): ").strip()

    if choice == "1":
        print(m["by_activity"].to_string())
    elif choice == "2":
        print(m["by_date"].to_string())
    elif choice == "3":
        print(m["by_duration"].to_string())
    elif choice == "4":
        print(m["weekly_trends"].to_string(na_rep="-"))
    else:
        print("Choose an option from 1 to 4.")


def main():
    csv_path = os.path.join(os.path.dirname(__file__), "fitness_activities.csv")
    tracker = FitnessTracker(csv_path)
    print("Personal Fitness Tracker Dashboard")
    print("Activities loaded:", len(tracker.df))

    while True:
        print("\nMain Menu:")
        print("1. Log Activity")
        print("2. View All Activities")
        print("3. Summary Report & Metrics")
        print("4. Filter Activities")
        print("5. Grouped Analysis")
        print("6. Visualizations")
        print("7. Exit")
        choice = input("Enter choice (1-7): ").strip()

        if choice == "7":
            break
        elif choice == "1":
            activity = choose_activity()
            minutes = read_number("Duration (minutes): ")
            calories = read_number("Calories burned: ")
            day = read_date("Date (YYYY-MM-DD, Enter for today): ")
            tracker.log_activity(activity, minutes, calories, day)
        elif tracker.df.empty:
            print("Add an activity first.")
        elif choice == "2":
            print(tracker.df.to_string(index=False))
        elif choice == "3":
            tracker.generate_report()
        elif choice == "4":
            filter_menu(tracker)
        elif choice == "5":
            analysis_menu(tracker)
        elif choice == "6":
            charts_menu(tracker)
        else:
            print("Choose an option from 1 to 7.")


if __name__ == "__main__":
    main()

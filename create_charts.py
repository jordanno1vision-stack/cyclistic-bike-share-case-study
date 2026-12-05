
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------------
# 1. FOLDER SETTINGS
# -----------------------------------

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "04 - Visualizations"

OUTPUT_DIR = DATA_DIR / "Charts"
OUTPUT_DIR.mkdir(exist_ok=True)

MEMBER_COLOR = "#2878B5"
CASUAL_COLOR = "#F28E2B"

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 15,
    "axes.titleweight": "bold",
    "savefig.dpi": 300
})


def load_csv(filename):
    path = DATA_DIR / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Cannot find: {path}\n"
            "Check the filename and folder."
        )

    return pd.read_csv(path)


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, bbox_inches="tight")
    plt.close()
    print(f"Created: {filename}")


# -----------------------------------
# 2. OVERALL RIDER COMPARISON
# -----------------------------------

df = load_csv("Overall rider comparison.csv")

labels = df["member_casual"].str.title()

colors = [
    MEMBER_COLOR if label.lower() == "member" else CASUAL_COLOR
    for label in labels
]

plt.figure(figsize=(8, 6))

plt.pie(
    df["total_rides"],
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.42, "edgecolor": "white"},
    pctdistance=0.78
)

plt.title("Overall Cyclistic Rider Comparison")
save_chart("01_overall_rider_comparison.png")


# -----------------------------------
# 3. AVERAGE RIDE DURATION
# -----------------------------------

df = load_csv("Average ride duration.csv")

df = df.set_index("member_casual").reindex(
    ["member", "casual"]
).reset_index()

x = range(len(df))
width = 0.35

plt.figure(figsize=(8, 6))

bars1 = plt.bar(
    [i - width / 2 for i in x],
    df["avg_ride_minutes"],
    width,
    label="Average",
    color=MEMBER_COLOR
)

bars2 = plt.bar(
    [i + width / 2 for i in x],
    df["median_ride_minutes"],
    width,
    label="Median",
    color=CASUAL_COLOR
)

plt.xticks(list(x), df["member_casual"].str.title())
plt.ylabel("Minutes")
plt.title("Average and Median Ride Duration")
plt.legend()
plt.bar_label(bars1, fmt="%.1f", padding=3)
plt.bar_label(bars2, fmt="%.1f", padding=3)
plt.grid(axis="y", alpha=0.2)

save_chart("02_average_ride_duration.png")


# -----------------------------------
# 4. RIDES BY DAY OF THE WEEK
# -----------------------------------

df = load_csv("Rides by day of the week.csv")

days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

df["day_of_week"] = df["day_of_week"].str.title()

df["day_of_week"] = pd.Categorical(
    df["day_of_week"],
    categories=days,
    ordered=True
)

pivot = df.pivot(
    index="day_of_week",
    columns="member_casual",
    values="total_rides"
).reindex(days)

ax = pivot[["member", "casual"]].plot(
    kind="bar",
    figsize=(11, 6),
    color=[MEMBER_COLOR, CASUAL_COLOR],
    width=0.8
)

ax.set_title("Cyclistic Rides by Day of the Week")
ax.set_xlabel("Day of Week")
ax.set_ylabel("Number of Rides")
ax.set_xticklabels(days, rotation=30, ha="right")
ax.legend(["Members", "Casual Riders"])
ax.grid(axis="y", alpha=0.2)

save_chart("03_rides_by_weekday.png")


# -----------------------------------
# 5. RIDES BY MONTH
# -----------------------------------

df = load_csv("Rides by month.csv")

month_names = {
    1: "Jan", 2: "Feb", 3: "Mar",
    4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep",
    10: "Oct", 11: "Nov", 12: "Dec"
}

df["ride_month"] = pd.to_numeric(df["ride_month"])

pivot = df.pivot(
    index="ride_month",
    columns="member_casual",
    values="total_rides"
).reindex(range(1, 13))

ax = pivot[["member", "casual"]].plot(
    kind="line",
    marker="o",
    linewidth=2.5,
    figsize=(11, 6),
    color=[MEMBER_COLOR, CASUAL_COLOR]
)

ax.set_title("Cyclistic Rides by Month")
ax.set_xlabel("Month")
ax.set_ylabel("Number of Rides")
ax.set_xticks(range(1, 13))
ax.set_xticklabels([month_names[i] for i in range(1, 13)])
ax.legend(["Members", "Casual Riders"])
ax.grid(alpha=0.25)

save_chart("04_rides_by_month.png")


# -----------------------------------
# 6. RIDES BY HOUR
# -----------------------------------

df = load_csv("Rides by hour.csv")

df["ride_hour"] = pd.to_numeric(df["ride_hour"])

pivot = df.pivot(
    index="ride_hour",
    columns="member_casual",
    values="total_rides"
).reindex(range(24))

ax = pivot[["member", "casual"]].plot(
    kind="line",
    marker="o",
    linewidth=2,
    figsize=(11, 6),
    color=[MEMBER_COLOR, CASUAL_COLOR]
)

ax.set_title("Cyclistic Rides by Hour of the Day")
ax.set_xlabel("Hour (24-hour clock)")
ax.set_ylabel("Number of Rides")
ax.set_xticks(range(24))
ax.legend(["Members", "Casual Riders"])
ax.grid(alpha=0.25)

save_chart("05_rides_by_hour.png")


# -----------------------------------
# 7. BIKE TYPE PREFERENCE
# -----------------------------------

df = load_csv("Bike type preference.csv")

pivot = df.pivot(
    index="rideable_type",
    columns="member_casual",
    values="percentage"
)

ax = pivot[["member", "casual"]].plot(
    kind="bar",
    figsize=(9, 6),
    color=[MEMBER_COLOR, CASUAL_COLOR],
    width=0.7
)

ax.set_title("Bike Type Preference by Rider Category")
ax.set_xlabel("Bike Type")
ax.set_ylabel("Percentage of Rides (%)")
ax.legend(["Members", "Casual Riders"])
ax.grid(axis="y", alpha=0.2)

ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=3)
ax.bar_label(ax.containers[1], fmt="%.1f%%", padding=3)

save_chart("06_bike_type_preference.png")


print("\nSUCCESS! All six charts have been created.")
print(f"Charts saved in: {OUTPUT_DIR}")

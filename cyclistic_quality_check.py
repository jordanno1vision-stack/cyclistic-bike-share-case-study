
import pandas as pd
from pathlib import Path

# ==========================================
# CYCLISTIC DATA QUALITY INVESTIGATION
# ==========================================

project_folder = Path(__file__).parent

input_file = (
    project_folder
    / "02 - Cleaned Data"
    / "cyclistic_combined_2025.csv"
)

report_folder = project_folder / "02 - Cleaned Data"
report_file = report_folder / "data_quality_report.txt"

print("CYCLISTIC DATA QUALITY INVESTIGATION")
print("====================================")

# Load the combined dataset
print("\nLoading combined dataset...")

df = pd.read_csv(input_file)

print("Dataset loaded successfully!")
print("Total records:", len(df))

# ==========================================
# 1. CHECK MISSING VALUES
# ==========================================

print("\n1. MISSING VALUES")
print("-----------------")

missing_values = df.isnull().sum()

for column, count in missing_values.items():
    print(f"{column}: {count}")

# ==========================================
# 2. CHECK DUPLICATE RIDE IDs
# ==========================================

print("\n2. DUPLICATE RIDE IDs")
print("---------------------")

duplicate_ids = df["ride_id"].duplicated().sum()

print("Duplicate ride IDs:", duplicate_ids)

# ==========================================
# 3. CHECK TIMESTAMP VALIDITY
# ==========================================

print("\n3. TIMESTAMP CHECK")
print("------------------")

df["started_at"] = pd.to_datetime(
    df["started_at"], errors="coerce"
)

df["ended_at"] = pd.to_datetime(
    df["ended_at"], errors="coerce"
)

invalid_timestamps = (
    df["started_at"].isna() |
    df["ended_at"].isna()
).sum()

print("Missing or invalid timestamps:", invalid_timestamps)

# ==========================================
# 4. CALCULATE RIDE DURATIONS
# ==========================================

print("\n4. RIDE DURATION CHECK")
print("----------------------")

df["ride_length_minutes"] = (
    df["ended_at"] - df["started_at"]
).dt.total_seconds() / 60

zero_or_negative = (
    df["ride_length_minutes"] <= 0
).sum()

long_rides = (
    df["ride_length_minutes"] > 1440
).sum()

short_rides = (
    (df["ride_length_minutes"] > 0) &
    (df["ride_length_minutes"] < 1)
).sum()

print("Zero or negative duration:", zero_or_negative)
print("Rides longer than 24 hours:", long_rides)
print("Rides shorter than 1 minute:", short_rides)

# ==========================================
# 5. CHECK RIDER CATEGORIES
# ==========================================

print("\n5. RIDER CATEGORIES")
print("-------------------")

print(df["member_casual"].value_counts(dropna=False))

# ==========================================
# 6. CHECK BIKE TYPES
# ==========================================

print("\n6. BIKE TYPES")
print("-------------")

print(df["rideable_type"].value_counts(dropna=False))

# ==========================================
# 7. SAVE DATA QUALITY REPORT
# ==========================================

with open(report_file, "w", encoding="utf-8") as report:

    report.write("CYCLISTIC DATA QUALITY REPORT\n")
    report.write("==============================\n\n")

    report.write(f"Total records: {len(df)}\n\n")

    report.write("MISSING VALUES:\n")
    report.write(missing_values.to_string())
    report.write("\n\n")

    report.write(f"Duplicate ride IDs: {duplicate_ids}\n")
    report.write(
        f"Missing or invalid timestamps: {invalid_timestamps}\n"
    )
    report.write(
        f"Zero or negative durations: {zero_or_negative}\n"
    )
    report.write(f"Rides longer than 24 hours: {long_rides}\n")
    report.write(f"Rides shorter than 1 minute: {short_rides}\n\n")

    report.write("RIDER CATEGORIES:\n")
    report.write(df["member_casual"].value_counts(dropna=False).to_string())
    report.write("\n\n")

    report.write("BIKE TYPES:\n")
    report.write(df["rideable_type"].value_counts(dropna=False).to_string())

print("\nINVESTIGATION COMPLETE!")
print("Report saved to:", report_file)

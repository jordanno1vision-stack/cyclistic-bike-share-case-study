
import pandas as pd
from pathlib import Path

# ==========================================
# CYCLISTIC FINAL DATA CLEANING - 2025
# ==========================================

project_folder = Path(__file__).parent

input_file = (
    project_folder
    / "02 - Cleaned Data"
    / "cyclistic_combined_2025.csv"
)

output_folder = project_folder / "02 - Cleaned Data"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "cyclistic_cleaned_2025.csv"
log_file = output_folder / "cleaning_log_2025.txt"

print("CYCLISTIC DATA CLEANING")
print("=======================")

# 1. Load original combined dataset
print("\nLoading dataset...")

df = pd.read_csv(input_file)

original_count = len(df)

print("Original rides:", original_count)

# 2. Convert timestamps into date/time format
print("\nChecking timestamps...")

df["started_at"] = pd.to_datetime(
    df["started_at"], format="mixed", errors="coerce"
)

df["ended_at"] = pd.to_datetime(
    df["ended_at"], format="mixed", errors="coerce"
)

# 3. Remove records with invalid timestamps
valid_timestamps = (
    df["started_at"].notna() &
    df["ended_at"].notna()
)

invalid_timestamp_count = (~valid_timestamps).sum()

df = df.loc[valid_timestamps].copy()

# 4. Calculate ride duration in minutes
df["ride_length_minutes"] = (
    df["ended_at"] - df["started_at"]
).dt.total_seconds() / 60

# 5. Remove zero or negative durations
invalid_duration_count = (
    df["ride_length_minutes"] <= 0
).sum()

df = df.loc[df["ride_length_minutes"] > 0].copy()

# 6. Remove rides longer than 24 hours
long_ride_count = (
    df["ride_length_minutes"] > 1440
).sum()

df = df.loc[df["ride_length_minutes"] <= 1440].copy()

# 7. Create additional analysis columns
df["day_of_week"] = df["started_at"].dt.day_name()

df["day_number"] = df["started_at"].dt.dayofweek

df["ride_month"] = df["started_at"].dt.month

df["ride_hour"] = df["started_at"].dt.hour

# Round ride duration to 2 decimal places
df["ride_length_minutes"] = (
    df["ride_length_minutes"].round(2)
)

# 8. Calculate final results
final_count = len(df)

total_removed = original_count - final_count

print("\nCLEANING RESULTS")
print("================")

print("Original rides:", original_count)
print("Invalid timestamps removed:", invalid_timestamp_count)
print("Zero/negative durations removed:", invalid_duration_count)
print("Rides over 24 hours removed:", long_ride_count)
print("Total rides removed:", total_removed)
print("Final rides retained:", final_count)

print("\nRIDER BREAKDOWN")
print("===============")

print(df["member_casual"].value_counts())

# 9. Save cleaned dataset
print("\nSaving cleaned dataset...")

df.to_csv(output_file, index=False)

# 10. Save cleaning documentation
with open(log_file, "w", encoding="utf-8") as report:

    report.write("CYCLISTIC 2025 DATA CLEANING LOG\n")
    report.write("================================\n\n")

    report.write(f"Original rides: {original_count}\n")
    report.write(
        f"Invalid timestamps removed: {invalid_timestamp_count}\n"
    )
    report.write(
        f"Zero/negative durations removed: {invalid_duration_count}\n"
    )
    report.write(
        f"Rides over 24 hours removed: {long_ride_count}\n"
    )
    report.write(f"Total rides removed: {total_removed}\n")
    report.write(f"Final rides retained: {final_count}\n\n")

    report.write("Cleaning decisions:\n")
    report.write("- Missing station information retained.\n")
    report.write("- Missing coordinates retained.\n")
    report.write("- Rides shorter than one minute retained.\n")
    report.write("- Zero/negative durations removed.\n")
    report.write("- Rides longer than 24 hours removed.\n\n")

    report.write("New columns created:\n")
    report.write("- ride_length_minutes\n")
    report.write("- day_of_week\n")
    report.write("- day_number\n")
    report.write("- ride_month\n")
    report.write("- ride_hour\n")

print("\nCLEANING COMPLETED!")
print("Cleaned dataset:", output_file)
print("Cleaning log:", log_file)


import pandas as pd
from pathlib import Path

# ==========================================
# CYCLISTIC BIKE-SHARE DATA ANALYSIS
# STEP 1: FIND THE DATA FILES
# ==========================================

# Locate the main project folder
project_folder = Path(__file__).parent

# Locate the Data folder
data_folder = project_folder / "Data"

# Find all CSV files
csv_files = sorted(data_folder.glob("*.csv"))

print("CYCLISTIC DATA ANALYSIS")
print("=======================")

print(f"\nNumber of CSV files found: {len(csv_files)}")

# Display each CSV filename
for file in csv_files:
    print(file.name)

# Check that all 12 files exist
if len(csv_files) != 12:
    print("\nWARNING: Python did not find all 12 CSV files.")
    print("Check that all monthly CSV files are inside the Data folder.")

else:
    print("\nSUCCESS: All 12 monthly files have been found!")

# ==========================================
# STEP 2: LOAD AND COMBINE THE DATA
# ==========================================

if len(csv_files) == 12:

    print("\nLoading monthly datasets...")

    monthly_data = []

    for file in csv_files:
        print(f"Loading: {file.name}")

        df = pd.read_csv(file)

        monthly_data.append(df)

    # Combine all 12 months into one dataset
    cyclistic_data = pd.concat(
        monthly_data,
        ignore_index=True
    )

    print("\nAll monthly datasets combined!")

    # ==========================================
    # STEP 3: DISPLAY DATA INFORMATION
    # ==========================================

    print("\nDATASET INFORMATION")
    print("===================")

    print("Total rides:", len(cyclistic_data))

    print("Total columns:", len(cyclistic_data.columns))

    print("\nColumn names:")
    print(list(cyclistic_data.columns))

    print("\nFirst five rows:")
    print(cyclistic_data.head())

    # ==========================================
    # STEP 4: SAVE THE COMBINED DATASET
    # ==========================================

    output_folder = project_folder / "02 - Cleaned Data"

    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "cyclistic_combined_2025.csv"

    cyclistic_data.to_csv(output_file, index=False)

    print("\nCOMBINED DATASET SAVED!")
    print(output_file)

    print("\nSTEP 1 COMPLETED SUCCESSFULLY!")

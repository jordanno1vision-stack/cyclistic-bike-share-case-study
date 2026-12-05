
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).parent

input_file = (
    project_folder
    / "02 - Cleaned Data"
    / "cyclistic_cleaned_2025.csv"
)

output_folder = (
    project_folder
    / "02 - Cleaned Data"
    / "BigQuery Upload"
)

output_folder.mkdir(exist_ok=True)

print("Splitting Cyclistic dataset...")
print("This may take a little while.")

chunk_size = 300_000

for number, chunk in enumerate(
    pd.read_csv(input_file, chunksize=chunk_size),
    start=1
):
    output_file = output_folder / f"cyclistic_part_{number:02d}.csv"

    chunk.to_csv(output_file, index=False)

    print(f"Created: {output_file.name} | {len(chunk):,} rows")

print("\nSPLITTING COMPLETED!")
print("Upload files are saved in:")
print(output_folder)

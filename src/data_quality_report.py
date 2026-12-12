
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
clean_path = project_path / "data" / "processed" / "clean"
rejected_path = project_path / "data" / "processed" / "rejected"
report_path = project_path / "reports"

report_path.mkdir(parents=True, exist_ok=True)

files = sorted(raw_path.glob("yellow_tripdata_2025-*.parquet"))

report = []

for file in files:

    month_name = file.stem.replace(" (1)", "")

    clean_file = clean_path / f"{month_name}_clean.parquet"
    rejected_file = rejected_path / f"{month_name}_rejected.parquet"

    clean_df = pd.read_parquet(clean_file)
    rejected_df = pd.read_parquet(rejected_file)

    original_rows = len(clean_df) + len(rejected_df)

    result = {
        "month": month_name,
        "original_rows": original_rows,
        "clean_rows": len(clean_df),
        "rejected_rows": len(rejected_df),
        "duplicate_records": rejected_df["rejection_reason"].str.contains(
            "Duplicate", na=False
        ).sum(),
        "invalid_dates": rejected_df["rejection_reason"].str.contains(
            "Invalid dates", na=False
        ).sum(),
        "invalid_duration": rejected_df["rejection_reason"].str.contains(
            "Invalid duration", na=False
        ).sum(),
        "invalid_distance": rejected_df["rejection_reason"].str.contains(
            "Invalid distance", na=False
        ).sum(),
        "invalid_fare": rejected_df["rejection_reason"].str.contains(
            "Invalid fare", na=False
        ).sum()
    }

    report.append(result)

    print("Completed:", month_name)

report_df = pd.DataFrame(report)

report_df.to_csv(
    report_path / "data_quality_report.csv",
    index=False
)

print("\nData quality report created!")
print(report_df.to_string(index=False))

print("\nTotal original records:", report_df["original_rows"].sum())
print("Total clean records:", report_df["clean_rows"].sum())
print("Total rejected records:", report_df["rejected_rows"].sum())


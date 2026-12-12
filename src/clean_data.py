
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
clean_path = project_path / "data" / "processed" / "clean"
rejected_path = project_path / "data" / "processed" / "rejected"

clean_path.mkdir(parents=True, exist_ok=True)
rejected_path.mkdir(parents=True, exist_ok=True)

files = sorted(raw_path.glob("yellow_tripdata_2025-*.parquet"))

print("Total files:", len(files))

for file in files:

    print("\nProcessing:", file.name)

    df = pd.read_parquet(file)

    original_rows = len(df)

    # Convert date columns into datetime format
    df["tpep_pickup_datetime"] = pd.to_datetime(
        df["tpep_pickup_datetime"], errors="coerce"
    )

    df["tpep_dropoff_datetime"] = pd.to_datetime(
        df["tpep_dropoff_datetime"], errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "trip_distance",
        "fare_amount",
        "total_amount"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Find duplicate records
    duplicate_rows = df.duplicated()

    # Check invalid records
    invalid_dates = (
        df["tpep_pickup_datetime"].isna()
        | df["tpep_dropoff_datetime"].isna()
    )

    invalid_duration = (
        df["tpep_dropoff_datetime"]
        <= df["tpep_pickup_datetime"]
    )

    invalid_distance = df["trip_distance"] <= 0

    invalid_fare = (
        (df["fare_amount"] < 0)
        | (df["total_amount"] < 0)
    )

    # Combine all validation conditions
    invalid_rows = (
        duplicate_rows
        | invalid_dates
        | invalid_duration
        | invalid_distance
        | invalid_fare
    )

    rejected = df.loc[invalid_rows].copy()
    clean = df.loc[~invalid_rows].copy()

    # Add reason for rejection
    rejected["rejection_reason"] = ""

    rejected.loc[duplicate_rows[invalid_rows], "rejection_reason"] += "Duplicate; "

    rejected.loc[invalid_dates[invalid_rows], "rejection_reason"] += "Invalid dates; "

    rejected.loc[invalid_duration[invalid_rows], "rejection_reason"] += "Invalid duration; "

    rejected.loc[invalid_distance[invalid_rows], "rejection_reason"] += "Invalid distance; "

    rejected.loc[invalid_fare[invalid_rows], "rejection_reason"] += "Invalid fare; "

    # Create useful analytical columns
    clean["trip_duration_minutes"] = (
        clean["tpep_dropoff_datetime"]
        - clean["tpep_pickup_datetime"]
    ).dt.total_seconds() / 60

    clean["pickup_date"] = clean["tpep_pickup_datetime"].dt.date
    clean["pickup_hour"] = clean["tpep_pickup_datetime"].dt.hour
    clean["pickup_month"] = clean["tpep_pickup_datetime"].dt.month
    clean["pickup_day"] = clean["tpep_pickup_datetime"].dt.day_name()

    # Save clean and rejected records
    month_name = file.stem.replace(" (1)", "")

    clean.to_parquet(
        clean_path / f"{month_name}_clean.parquet",
        index=False
    )

    rejected.to_parquet(
        rejected_path / f"{month_name}_rejected.parquet",
        index=False
    )

    print("Original rows:", original_rows)
    print("Clean rows:", len(clean))
    print("Rejected rows:", len(rejected))
    print("Saved successfully")

print("\nAll monthly files processed!")

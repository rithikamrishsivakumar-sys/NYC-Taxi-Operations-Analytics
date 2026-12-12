
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent

rejected_path = project_path / "data" / "processed" / "rejected"

file = rejected_path / "yellow_tripdata_2025-11_rejected.parquet"

df = pd.read_parquet(file)

print("Rejected records:", len(df))

print("\nRejection reason counts:")
print(df["rejection_reason"].value_counts())

print("\nSample invalid fare records:")
invalid_fares = df[
    df["rejection_reason"].str.contains("Invalid fare", na=False)
]

print(
    invalid_fares[
        ["fare_amount", "total_amount", "trip_distance", "rejection_reason"]
    ].head(10).to_string(index=False)
)

print("\nSample invalid distance records:")
invalid_distances = df[
    df["rejection_reason"].str.contains("Invalid distance", na=False)
]

print(
    invalid_distances[
        ["trip_distance", "fare_amount", "total_amount", "rejection_reason"]
    ].head(10).to_string(index=False)
)

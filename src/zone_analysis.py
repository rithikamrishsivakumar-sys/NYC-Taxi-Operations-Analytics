
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent

mapped_path = project_path / "data" / "processed" / "mapped"
output_path = project_path / "reports" / "business_analysis"

output_path.mkdir(parents=True, exist_ok=True)

files = sorted(mapped_path.glob("*_mapped.parquet"))

pickup_results = []
dropoff_results = []

for file in files:

    print("Analyzing:", file.name)

    df = pd.read_parquet(file)

    # Pickup zone analysis
    pickup = df.groupby(
        ["pickup_borough", "pickup_zone"],
        dropna=False
    ).agg(
        total_trips=("total_amount", "size"),
        total_revenue=("total_amount", "sum")
    ).reset_index()

    pickup_results.append(pickup)

    # Drop-off zone analysis
    dropoff = df.groupby(
        ["dropoff_borough", "dropoff_zone"],
        dropna=False
    ).agg(
        total_trips=("total_amount", "size"),
        total_revenue=("total_amount", "sum")
    ).reset_index()

    dropoff_results.append(dropoff)

# Combine monthly results
pickup_report = (
    pd.concat(pickup_results)
    .groupby(["pickup_borough", "pickup_zone"], dropna=False)
    .agg(
        total_trips=("total_trips", "sum"),
        total_revenue=("total_revenue", "sum")
    )
    .reset_index()
)

dropoff_report = (
    pd.concat(dropoff_results)
    .groupby(["dropoff_borough", "dropoff_zone"], dropna=False)
    .agg(
        total_trips=("total_trips", "sum"),
        total_revenue=("total_revenue", "sum")
    )
    .reset_index()
)

# Get top 10 zones
top_pickup = pickup_report.sort_values(
    "total_trips", ascending=False
).head(10)

top_dropoff = dropoff_report.sort_values(
    "total_trips", ascending=False
).head(10)

# Save reports
top_pickup.to_csv(output_path / "top_pickup_zones.csv", index=False)
top_dropoff.to_csv(output_path / "top_dropoff_zones.csv", index=False)

print("\nTop 10 pickup zones:")
print(top_pickup.to_string(index=False))

print("\nTop 10 drop-off zones:")
print(top_dropoff.to_string(index=False))

print("\nZone analysis completed!")

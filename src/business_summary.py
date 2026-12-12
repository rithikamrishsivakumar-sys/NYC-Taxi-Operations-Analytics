
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent

mapped_path = project_path / "data" / "processed" / "mapped"
output_path = project_path / "reports" / "business_analysis"

output_path.mkdir(parents=True, exist_ok=True)

files = sorted(mapped_path.glob("*_mapped.parquet"))

monthly_results = []
hourly_results = []
borough_results = []

for file in files:

    print("Analyzing:", file.name)

    df = pd.read_parquet(file)

    # Monthly performance
    monthly_results.append({
        "month": file.stem.replace("yellow_tripdata_", "").replace("_mapped", ""),
        "total_trips": len(df),
        "total_revenue": df["total_amount"].sum(),
        "average_fare": df["fare_amount"].mean(),
        "average_distance": df["trip_distance"].mean(),
        "average_duration": df["trip_duration_minutes"].mean()
    })

    # Hourly demand
    hourly = df.groupby("pickup_hour").agg(
        total_trips=("pickup_hour", "size"),
        total_revenue=("total_amount", "sum")
    ).reset_index()

    hourly_results.append(hourly)

    # Borough performance
    borough = df.groupby("pickup_borough", dropna=False).agg(
        total_trips=("total_amount", "size"),
        total_revenue=("total_amount", "sum"),
        average_revenue=("total_amount", "mean")
    ).reset_index()

    borough_results.append(borough)

# Combine monthly summaries
monthly_report = pd.DataFrame(monthly_results)

hourly_report = (
    pd.concat(hourly_results)
    .groupby("pickup_hour")
    .agg(
        total_trips=("total_trips", "sum"),
        total_revenue=("total_revenue", "sum")
    )
    .reset_index()
)

borough_report = (
    pd.concat(borough_results)
    .groupby("pickup_borough", dropna=False)
    .agg(
        total_trips=("total_trips", "sum"),
        total_revenue=("total_revenue", "sum")
    )
    .reset_index()
)

# Save reports
monthly_report.to_csv(output_path / "monthly_performance.csv", index=False)
hourly_report.to_csv(output_path / "hourly_demand.csv", index=False)
borough_report.to_csv(output_path / "borough_performance.csv", index=False)

print("\nBusiness analysis completed!")

print("\nMonthly performance:")
print(monthly_report.to_string(index=False))

print("\nHourly demand:")
print(hourly_report.sort_values("total_trips", ascending=False).head(10).to_string(index=False))

print("\nBorough performance:")
print(borough_report.sort_values("total_revenue", ascending=False).to_string(index=False))

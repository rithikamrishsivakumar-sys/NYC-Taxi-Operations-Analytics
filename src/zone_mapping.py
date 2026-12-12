
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
clean_path = project_path / "data" / "processed" / "clean"
mapped_path = project_path / "data" / "processed" / "mapped"

mapped_path.mkdir(parents=True, exist_ok=True)

lookup_file = raw_path / "taxi_zone_lookup (1).csv"

zones = pd.read_csv(lookup_file)

print("Zone lookup loaded:", len(zones), "zones")

# Prepare pickup and drop-off lookup tables
pickup_zones = zones.rename(columns={
    "LocationID": "PULocationID",
    "Borough": "pickup_borough",
    "Zone": "pickup_zone"
})

dropoff_zones = zones.rename(columns={
    "LocationID": "DOLocationID",
    "Borough": "dropoff_borough",
    "Zone": "dropoff_zone"
})

files = sorted(clean_path.glob("yellow_tripdata_2025-*_clean.parquet"))

print("Monthly files found:", len(files))

for file in files:

    print("\nProcessing:", file.name)

    df = pd.read_parquet(file)

    # Map pickup locations
    df = df.merge(
        pickup_zones[
            ["PULocationID", "pickup_borough", "pickup_zone"]
        ],
        on="PULocationID",
        how="left"
    )

    # Map drop-off locations
    df = df.merge(
        dropoff_zones[
            ["DOLocationID", "dropoff_borough", "dropoff_zone"]
        ],
        on="DOLocationID",
        how="left"
    )

    output_file = mapped_path / file.name.replace(
        "_clean.parquet", "_mapped.parquet"
    )

    df.to_parquet(output_file, index=False)

    print("Mapped rows:", len(df))
    print("Pickup zones missing:", df["pickup_zone"].isna().sum())
    print("Drop-off zones missing:", df["dropoff_zone"].isna().sum())
    print("Saved:", output_file.name)

print("\nZone mapping completed!")

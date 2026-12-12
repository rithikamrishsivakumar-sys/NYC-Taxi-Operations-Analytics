
from pathlib import Path
import pandas as pd

project_path = Path(__file__).resolve().parent.parent
raw_path = project_path / "data" / "raw"

file = next(raw_path.glob("yellow_tripdata_2025-01*.parquet"))

df = pd.read_parquet(file)

print("Columns in our dataset:")
print(df.columns.tolist())

print("\nTaxi zone lookup available:")
print((raw_path / "taxi_zone_lookup.csv").exists())


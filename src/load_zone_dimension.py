
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "data" / "raw" / "taxi_zone_lookup (1).csv"

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="root",
    host="localhost",
    port=5432,
    database="nyc_taxi_analytics"
)

engine = create_engine(connection_url)

try:
    df = pd.read_csv(file_path)

    print("Original zone data:")
    print(df.head())

    print("\nTotal zones:", len(df))

    df.to_sql(
        name="dim_taxi_zones",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("\nTaxi zone dimension loaded successfully!")

finally:
    engine.dispose()

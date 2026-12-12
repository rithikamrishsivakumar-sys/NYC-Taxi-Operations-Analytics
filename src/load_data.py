
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL

project_folder = Path(__file__).resolve().parent.parent

reports_folder = project_folder / "reports" / "business_analysis"

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="root",
    host="localhost",
    port=5432,
    database="nyc_taxi_analytics"
)

engine = create_engine(connection_url)

files = {
    "monthly_performance": "monthly_performance.csv",
    "hourly_demand": "hourly_demand.csv",
    "borough_performance": "borough_performance.csv",
    "top_pickup_zones": "top_pickup_zones.csv",
    "top_dropoff_zones": "top_dropoff_zones.csv"
}

for table_name, file_name in files.items():

    file_path = reports_folder / file_name

    df = pd.read_csv(file_path)

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name}: {len(df)} records loaded")

engine.dispose()

print("All business summary tables loaded successfully!")

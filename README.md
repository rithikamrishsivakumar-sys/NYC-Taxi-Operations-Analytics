# NYC Taxi Operations Analytics

## 2025 Data Analytics Project

An end-to-end data analytics project using New York City Yellow Taxi trip records to analyse trip demand, revenue trends, borough performance, and pickup and drop-off locations.

The project transforms raw taxi trip data into business insights using Python, Pandas, PostgreSQL, SQL, and Power BI.

## Project Objectives

- Analyse taxi trip demand across different times of the day.
- Understand monthly trip and revenue trends.
- Compare taxi activity and revenue across NYC boroughs.
- Identify high-performing pickup and drop-off zones.
- Perform data cleaning and quality checks.
- Build an interactive Power BI dashboard to communicate findings.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| PyArrow | Reading and writing Parquet files |
| PostgreSQL | Storing analytical results |
| SQL | Business analysis and querying |
| SQLAlchemy | Connecting Python to PostgreSQL |
| Power BI | Interactive dashboard and visualisation |

## Dataset

**Dataset:** NYC Yellow Taxi Trip Records  
**Period:** January 2025 – December 2025  
**Format:** Parquet

The original dataset contains 48,722,602 trip records.

After the initial cleaning and validation process:

- Retained records: 44,182,744
- Rejected records: 4,539,858

The project also uses the NYC Taxi Zone Lookup dataset to identify pickup and drop-off boroughs and zones.

## Project Workflow

1. **Data Collection:** Obtain the monthly Yellow Taxi Parquet files and taxi zone lookup file.
2. **Data Cleaning:** Check duplicates, missing or invalid dates, trip duration, distance, and fare values.
3. **Data Transformation:** Create additional time-based columns and prepare cleaned datasets.
4. **Zone Mapping:** Join taxi zone information to identify pickup and drop-off locations.
5. **Business Analysis:** Generate monthly, hourly, borough, and zone-level summaries.
6. **Database Loading:** Load analytical summary tables into PostgreSQL.
7. **SQL Analysis:** Query the database to investigate business performance.
8. **Visualisation:** Build a three-page Power BI dashboard.

## Power BI Dashboard

The dashboard contains three pages:

### Page 1 – Executive Overview
- Total Trips
- Total Revenue
- Average Fare
- Average Trip Duration
- Monthly Revenue Trend
- Hourly Taxi Demand

### Page 2 – Borough Performance Analysis
- Revenue by Pickup Borough
- Trips by Pickup Borough
- Average Revenue Per Trip by Borough

### Page 3 – Taxi Zone Analysis
- Top 10 Pickup Zones by Trips
- Top 10 Drop-off Zones by Trips
- Top 10 Pickup Zones by Revenue

## Key Findings

- The cleaned dataset contains approximately 44.18 million trips.
- Total recorded revenue is approximately $1.28 billion.
- Manhattan accounts for approximately 86% of retained trips.
- 6 PM records the highest hourly trip volume.
- JFK Airport is a leading pickup zone by trip volume and has the highest revenue among the top ten pickup zones analysed.
- December records the highest monthly revenue in the analysis.

## Project Structure

```text
NYC-Taxi-Operations-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   ├── clean_data.py
│   ├── data_quality_report.py
│   ├── inspect_rejected_data.py
│   ├── zone_mapping.py
│   ├── business_summary.py
│   ├── zone_analysis.py
│   ├── load_data.py
│   └── load_zone_dimension.py
│
├── sql/
│
├── powerbi/
│
├── reports/
│   ├── data_quality_report.csv
│   └── business_analysis/
│
├── README.md
└── requirements.txt
```

## How to Run the Project

1. Clone the repository.
2. Install the required Python dependencies.
3. Download the 2025 NYC Yellow Taxi Parquet files and taxi zone lookup CSV.
4. Place the downloaded files in the appropriate `data/raw/` folders.
5. Configure PostgreSQL and create the project database.
6. Update the database connection configuration.
7. Run the Python scripts in pipeline order.
8. Open the Power BI report to explore the dashboard.

The raw Parquet datasets are not included in the repository because of their large size.

## Limitations

- The initial cleaning rules reject negative fares and zero or negative trip distances. Some rejected records may represent legitimate adjustments or special cases.
- Some taxi zone records have missing or unknown borough mappings.
- Revenue analysis represents the recorded trip amounts retained by the cleaning process.
- The project analyses monthly batch data; it does not implement real-time streaming.

## Future Improvements

- Review fare and distance validation rules to handle legitimate edge cases.
- Automate the data pipeline using Apache Airflow.
- Explore distributed processing using Apache Spark.
- Add incremental data loading.
- Develop automated data quality monitoring.

## Author

Data Analytics Portfolio Project

**Tools:** Python | Pandas | PostgreSQL | SQL | Power BI
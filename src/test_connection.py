
from sqlalchemy import create_engine, text, URL

username = "postgres"
password = "root"

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host="localhost",
    port=5432,
    database="nyc_taxi_analytics"
)

engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print("PostgreSQL connected successfully!")
        print(result.fetchone()[0])

except Exception as e:
    print("Connection failed!")
    print(e)

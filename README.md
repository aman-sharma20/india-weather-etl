# India Weather Data ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that collects real-time weather data for 10 major Indian cities using the Open-Meteo API, processes it with Pandas, and stores the cleaned data in PostgreSQL.

## Project Overview

This project automates the collection and processing of current weather information for 10 Indian cities.

The pipeline extracts weather data from an API, transforms and validates the data, and loads the final dataset into a PostgreSQL database.

## Cities Covered

- Delhi
- Mumbai
- Bengaluru
- Chennai
- Hyderabad
- Kolkata
- Pune
- Jaipur
- Ahmedabad
- Chandigarh

## Technologies Used

- Python
- Pandas
- Requests
- Open-Meteo API
- PostgreSQL
- SQLAlchemy
- psycopg2
- python-dotenv
- Logging

## ETL Workflow

### 1. Extract

- Fetches current weather data from the Open-Meteo API.
- Collects temperature, humidity, apparent temperature, precipitation, and wind speed.
- Saves raw API responses in JSON format.

### 2. Transform

- Converts JSON records into a Pandas DataFrame.
- Removes duplicate city records.
- Handles missing values.
- Converts timestamps into datetime format.
- Rounds weather measurements to two decimal places.
- Saves cleaned data as a CSV file.

### 3. Load

- Reads the processed CSV file.
- Renames the interval column to match the PostgreSQL table.
- Connects to PostgreSQL using SQLAlchemy.
- Replaces previous weather records with the latest extracted records.

## Project Structure

```text
india-weather-etl/
│
├── config/
│   └── cities.py
│
├── data/
│   ├── raw/
│   │   └── weather_data.json
│   │
│   └── processed/
│       └── weather_data.csv
│
├── logs/
│   └── pipeline.log
│
├── sql/
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── .env
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/india-weather-etl.git
cd india-weather-etl
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install pandas requests sqlalchemy psycopg2-binary python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
PG_USER=postgres
PG_PASSWORD=your_postgres_password
PG_HOST=localhost
PG_PORT=5432
PG_DATABASE=weather_db
```

### 5. Create PostgreSQL database

```sql
CREATE DATABASE weather_db;
```

Connect to the database and create the table:

```sql
CREATE TABLE weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(50),
    time TIMESTAMP,
    interval_seconds INTEGER,
    temperature_2m DECIMAL(5,2),
    relative_humidity_2m INTEGER,
    apparent_temperature DECIMAL(5,2),
    precipitation DECIMAL(6,2),
    wind_speed_10m DECIMAL(6,2)
);
```

## Run the Pipeline

Execute the complete ETL pipeline with one command:

```bash
python -m src.pipeline
```

## SQL Queries

Check total records:

```sql
SELECT COUNT(*) FROM weather_data;
```

View weather data for all cities:

```sql
SELECT * FROM weather_data;
```

Find the city with the highest temperature:

```sql
SELECT city, temperature_2m
FROM weather_data
ORDER BY temperature_2m DESC
LIMIT 1;
```

Find the city with the highest wind speed:

```sql
SELECT city, wind_speed_10m
FROM weather_data
ORDER BY wind_speed_10m DESC
LIMIT 1;
```

## Data Validation

The pipeline performs basic data quality checks:

- Duplicate city removal.
- Missing value handling.
- Datetime conversion.
- Numeric value rounding.
- Record count verification.

## Logging and Error Handling

The project uses Python's logging module to track:

- Extraction progress.
- Transformation progress.
- Database loading status.
- Errors and exception tracebacks.

Log files are stored in the `logs/` directory.

## Project Results

- Successfully extracted weather data for 10 Indian cities.
- Processed and validated 10 records.
- Loaded 10 records into PostgreSQL.
- Implemented an integrated Extract, Transform, Load workflow.

## Future Improvements

- Schedule automated data extraction.
- Store historical weather records instead of replacing previous data.
- Build a weather analytics dashboard.
- Add automated data quality checks.

## API Reference

Open-Meteo API: https://open-meteo.com/en/docs

---

**Author:** Aman Sharma

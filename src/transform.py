
import pandas as pd
import json
import logging

from pathlib import Path


# Logging configuration
LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# File paths
RAW_FILE = Path("data/raw/weather_data.json")

PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def transform_weather():

    logging.info("Weather data transformation started")

    try:

        # Read raw JSON data
        with open(RAW_FILE, "r") as file:
            data = json.load(file)

        logging.info("Raw JSON data loaded successfully")

        records = []

        for item in data:
            record = {
                "city": item["city"],
                **item["weather"]
            }

            records.append(record)

        df = pd.DataFrame(records)

        logging.info(f"Total records before cleaning: {len(df)}")

        # Remove duplicate cities
        df = df.drop_duplicates(subset=["city"])

        logging.info("Duplicate cities removed")

        # Handle missing values
        df = df.dropna()

        logging.info("Missing values handled")

        # Convert time column to datetime
        df["time"] = pd.to_datetime(df["time"])

        # Round weather values
        weather_columns = [
            "temperature_2m",
            "apparent_temperature",
            "precipitation",
            "wind_speed_10m"
        ]

        df[weather_columns] = df[weather_columns].round(2)

        logging.info("Weather data transformation completed")

        # Validate data
        print("Missing values:")
        print(df.isnull().sum())

        print("Duplicate cities:", df["city"].duplicated().sum())

        # Save processed data
        output_file = PROCESSED_DIR / "weather_data.csv"

        df.to_csv(output_file, index=False)

        logging.info(f"Processed data saved to: {output_file}")
        logging.info(f"Total records after cleaning: {len(df)}")

        print(f"Processed data saved to: {output_file}")
        print(df)

        return df

    except Exception:

        logging.exception("Weather data transformation failed")

        raise


if __name__ == "__main__":

    transform_weather()

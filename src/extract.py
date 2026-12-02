
import requests
import json
import logging

from pathlib import Path
from config.cities import CITIES


# Logging configuration
LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# API configuration
API_URL = "https://api.open-meteo.com/v1/forecast"

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)


def extract_weather():

    records = []

    logging.info("Weather data extraction started")

    try:

        for city in CITIES:

            logging.info(f"Fetching weather data for {city['name']}")

            params = {
                "latitude": city["latitude"],
                "longitude": city["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m",
                "timezone": "Asia/Kolkata"
            }

            response = requests.get(
                API_URL,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            records.append({
                "city": city["name"],
                "weather": data["current"]
            })

            logging.info(
                f"Successfully fetched data for {city['name']}"
            )

        # Save raw data as JSON
        file_path = RAW_DIR / "weather_data.json"

        with open(file_path, "w") as file:
            json.dump(records, file, indent=4)

        logging.info(f"Raw data saved to: {file_path}")

        logging.info(
            "Weather data extraction completed successfully"
        )

        print(f"Raw data saved to: {file_path}")
        print(f"Total cities extracted: {len(records)}")

        return records

    except Exception:

        logging.exception("Weather data extraction failed")

        raise


if __name__ == "__main__":

    weather_data = extract_weather()

    print(weather_data)

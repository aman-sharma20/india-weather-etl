
import pandas as pd
import os
import logging

from pathlib import Path
from sqlalchemy import create_engine, URL, text
from dotenv import load_dotenv


# Load environment variables
load_dotenv()


# Logging configuration
LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# File path
CSV_FILE = Path("data/processed/weather_data.csv")


def load_weather():

    engine = None

    logging.info("Weather data loading started")

    try:

        # Read processed CSV
        df = pd.read_csv(CSV_FILE)

        logging.info(f"CSV data loaded successfully: {len(df)} records")

        # Rename column to match PostgreSQL table
        df.rename(
            columns={"interval": "interval_seconds"},
            inplace=True
        )

        # Database connection
        connection_url = URL.create(
            "postgresql+psycopg2",
            username=os.getenv("PG_USER"),
            password=os.getenv("PG_PASSWORD"),
            host=os.getenv("PG_HOST"),
            port=int(os.getenv("PG_PORT")),
            database=os.getenv("PG_DATABASE")
        )

        engine = create_engine(connection_url)

        logging.info("PostgreSQL connection created")

        # Remove old records
        with engine.begin() as connection:

            connection.execute(
                text("DELETE FROM weather_data")
            )

        logging.info("Old weather records deleted")

        # Insert latest records
        df.to_sql(
            name="weather_data",
            con=engine,
            if_exists="append",
            index=False
        )

        logging.info(
            f"Successfully loaded {len(df)} records into PostgreSQL"
        )

        print(f"Successfully loaded {len(df)} records!")

    except Exception:

        logging.exception("Weather data loading failed")

        raise

    finally:

        if engine is not None:
            engine.dispose()

            logging.info("Database connection disposed")


if __name__ == "__main__":

    load_weather()

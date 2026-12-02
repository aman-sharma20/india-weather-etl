from src.extract import extract_weather
from src.transform import transform_weather
from src.load import load_weather


def run_pipeline():

    print("Starting Weather ETL Pipeline...")

    print("\nStep 1: Extracting data...")
    extract_weather()

    print("\nStep 2: Transforming data...")
    transform_weather()

    print("\nStep 3: Loading data...")
    load_weather()

    print("\nWeather ETL Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
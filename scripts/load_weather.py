"""
Load Weather Data into Cloud Database (Azure SQL or AWS RDS)

Author: Kavya K
"""

import pandas as pd
import os
import logging
import sys
from sqlalchemy import create_engine
from urllib.parse import quote_plus

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_weather(target):

    logging.info(f"Starting data load into {target.upper()}")

    cleaned_file = "../data/cleaned/weather_cleaned.csv"

    if not os.path.exists(cleaned_file):
        logging.error("Cleaned CSV not found.")
        return

    df = pd.read_csv(cleaned_file)
    logging.info(f"Read {len(df)} rows")

    # AZURE CONNECTION
    
    if target.lower() == "azure":

        server = os.getenv("AZURE_SQL_SERVER")
        database = os.getenv("AZURE_SQL_DATABASE")
        username = os.getenv("AZURE_SQL_USERNAME")
        password = os.getenv("AZURE_SQL_PASSWORD")

        password_encoded = quote_plus(password)

        connection_string = (
            f"mssql+pyodbc://{username}:{password_encoded}@{server}:1433/"
            f"{database}?driver=ODBC+Driver+18+for+SQL+Server"
        )

    
    # AWS CONNECTION
    
    elif target.lower() == "aws":

        endpoint = os.getenv("AWS_DB_HOST")
        database = os.getenv("AWS_DB_NAME")
        username = os.getenv("AWS_DB_USER")
        password = os.getenv("AWS_DB_PASSWORD") 

        password_encoded = quote_plus(password)

        connection_string = (
            f"postgresql://{username}:{password_encoded}@{endpoint}:5432/{database}"
        )

    else:
        logging.error("Invalid target. Use 'azure' or 'aws'")
        return

    engine = create_engine(connection_string)

    df.to_sql("weather_data", engine, if_exists="replace", index=False)

    logging.info("Data loaded successfully")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python load_weather.py azure|aws")
    else:
        load_weather(sys.argv[1])
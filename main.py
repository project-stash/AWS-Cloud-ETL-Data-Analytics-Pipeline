import os
import pandas as pd
import requests
import boto3
from datetime import datetime, timezone

# AWS Configuration
bucket_name = "my-python-etl-project-2026"


# EXTRACT
def extract():
    url = "https://api.coingecko.com/api/v3/coins/markets"

    headers = {
        "x-cg-demo-api-key": os.environ["COINGECKO_API_KEY"]
    }

    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 100,
        "page": 1,
        "sparkline": "false"
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    df = pd.DataFrame(response.json())

    print(f"Extracted {len(df)} records")
    return df


# TRANSFORM
def transform(df):
    columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h",
        "last_updated"
    ]

    df = df[columns].copy()

    # Remove duplicates
    df.drop_duplicates(subset=["id"], inplace=True)

    # Convert timestamp
    df["last_updated"] = pd.to_datetime(
        df["last_updated"],
        utc=True,
        errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    # Remove rows missing essential data
    df.dropna(
        subset=["id", "current_price"],
        inplace=True
    )

    # Add extraction timestamp
    df["extracted_at"] = datetime.now(timezone.utc)

    print(f"Transformed {len(df)} records")
    return df


# LOAD TO AWS S3
def load(df):
    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S"
    )

    file_name = f"crypto_{timestamp}.csv"

    # Save DataFrame to CSV
    df.to_csv(file_name, index=False)

    # Connect to AWS S3
    s3 = boto3.client(
        "s3",
        region_name="us-east-2"
    )

    # Upload CSV
    s3.upload_file(
        file_name,
        bucket_name,
        f"raw/{file_name}"
    )

    print(f"Uploaded {file_name} to AWS S3")


# RUN ETL PIPELINE
def run_pipeline():
    df = extract()
    df = transform(df)
    load(df)


if __name__ == "__main__":
    run_pipeline()

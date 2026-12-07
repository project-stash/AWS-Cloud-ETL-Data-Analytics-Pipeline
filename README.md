# AWS Cloud ETL & Data Analytics Pipeline

## Overview

An automated cloud-based ETL pipeline that extracts cryptocurrency market data from the CoinGecko API, transforms it using Python and Pandas, and loads processed datasets into Amazon S3. The pipeline is orchestrated using Apache Airflow within a Docker environment.

## Technologies

- Python
- Apache Airflow
- Amazon S3
- Docker 
- Pandas
- Boto3
- CoinGecko REST API

## Key Features

- Automated ingestion of market data for 100 cryptocurrencies.
- Data cleaning, transformation, and duplicate removal.
- Cloud-based data storage using Amazon S3.
- Automated workflow scheduling and task retries.
- Containerized execution environment.
- Environment-based credential management.

## Getting Started

1. Clone the repository.
2. Configure AWS credentials and CoinGecko API key in a local `.env` file.
3. Configure your S3 bucket.
4. Initialize and start Airflow:

```bash
docker compose up airflow-init
docker compose up -d
```

5. Access Airflow at `http://localhost:8080` and trigger the ETL pipeline.

## Future Improvements

- Independent ETL tasks
- Idempotent pipeline execution
- Automated data quality validation
- Amazon Redshift integration
- Automated testing and CI/CD
- Analytics dashboard

## Author

Jack Hu

from airflow.sdk import dag, task
from datetime import timedelta
import pendulum


@dag(
    dag_id="coingecko_etl_pipeline",
    description="Daily cryptocurrency ETL pipeline",
    schedule="0 12 * * *",
    start_date=pendulum.datetime(
        2026, 11, 28, tz="UTC"
    ),
    catchup=False,
    max_active_runs=1,
    default_args={
        "owner": "data_engineer",
        "retries": 3,
        "retry_delay": timedelta(minutes=5),
        "retry_exponential_backoff": True,
        "execution_timeout": timedelta(minutes=10)
    },
    tags=["crypto", "aws", "etl"]
)
def crypto_pipeline():

    @task
    def execute_etl():
        from main import run_pipeline
        run_pipeline()

    execute_etl()


crypto_pipeline()

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator


# Default task configuration
default_args = {
    "owner": "salil",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}


# Task functions
def extract():
    print("Extracting data...")


def transform():
    print("Transforming data...")


def load():
    print("Loading data into database...")


# Define DAG
with DAG(
    dag_id="data_pipeline",
    default_args=default_args,
    description="Simple ETL pipeline",
    start_date=datetime(2026, 11, 1),
    schedule="@daily",
    catchup=False,
    tags=["etl", "data-pipeline"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract",
        python_callable=extract,
    )

    transform_task = PythonOperator(
        task_id="transform",
        python_callable=transform,
    )

    load_task = PythonOperator(
        task_id="load",
        python_callable=load,
    )

    # Define task dependencies
    extract_task >> transform_task >> load_task

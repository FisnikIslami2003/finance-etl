from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

from extract_crypto_data import main as crypto_extract
from extract_exchange_rate import main as exchange_extract
from extract_inflation import main as inflation_extract

from transform_cryptodata import main as crypto_transform
from transform_exchangerate import main as exchange_transform
from transform_inflationdata import main as inflation_transform

from crypto_toSql import main as crypto_load
from exchange_toSql import main as exchange_load
from inflation_toSql import main as inflation_load

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="finance_etl_pipeline",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["finance", "etl"],
) as dag:

    crypto_extract_task = PythonOperator(
        task_id="crypto_extract",
        python_callable=crypto_extract,
    )

    crypto_transform_task = PythonOperator(
        task_id="crypto_transform",
        python_callable=crypto_transform,
    )

    crypto_load_task = PythonOperator(
        task_id="crypto_load",
        python_callable=crypto_load,
    )

    exchange_extract_task = PythonOperator(
        task_id="exchange_extract",
        python_callable=exchange_extract,
    )

    exchange_transform_task = PythonOperator(
        task_id="exchange_transform",
        python_callable=exchange_transform,
    )

    exchange_load_task = PythonOperator(
        task_id="exchange_load",
        python_callable=exchange_load,
    )

    inflation_extract_task = PythonOperator(
        task_id="inflation_extract",
        python_callable=inflation_extract,
    )

    inflation_transform_task = PythonOperator(
        task_id="inflation_transform",
        python_callable=inflation_transform,
    )

    inflation_load_task = PythonOperator(
        task_id="inflation_load",
        python_callable=inflation_load,
    )

    crypto_extract_task >> crypto_transform_task >> crypto_load_task
    exchange_extract_task >> exchange_transform_task >> exchange_load_task
    inflation_extract_task >> inflation_transform_task >> inflation_load_task

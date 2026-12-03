from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-python',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["kraken", 'commit:e383f716f06d875d822acdc71855e8f3e1df3ab4'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-groupe-9/kraken-sample-python:e383f716f06d875d822acdc71855e8f3e1df3ab4',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

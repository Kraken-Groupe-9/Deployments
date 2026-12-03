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
    tags=["kraken", 'commit:254f8755f872c7d97d6ef81881efb709d41623b2'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-groupe-9/kraken-sample-python:254f8755f872c7d97d6ef81881efb709d41623b2',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

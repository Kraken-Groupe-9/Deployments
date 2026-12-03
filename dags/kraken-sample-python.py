from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-python',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["kraken", 'commit:4c161929d4ba02d1b8c7bdd80dde59a724ae9677'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-groupe-9/kraken-sample-python:4c161929d4ba02d1b8c7bdd80dde59a724ae9677',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

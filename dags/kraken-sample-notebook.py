from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-notebook',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["kraken", 'commit:da9d2e0942a9ea15534f92bc3d3b2c5a3e1e999a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-groupe-9/kraken-sample-notebook:da9d2e0942a9ea15534f92bc3d3b2c5a3e1e999a',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

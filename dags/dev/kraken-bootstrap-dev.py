from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:d482c9dbe0395fcd718b8f752008882e9811b5e1'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/c4rpz/kraken-bootstrap@sha256:7a4c6c9e9b117422debeac49866995978dacfd4b1ce1f9ea0a55257b39969180',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:e0cec54d51c200482a6cd47397144470bf53758b'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/c4rpz/kraken-bootstrap:e0cec54d51c200482a6cd47397144470bf53758b',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

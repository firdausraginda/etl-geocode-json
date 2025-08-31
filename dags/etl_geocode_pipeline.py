import os
import sys
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../")))
from src.utils.reader import read_json
from src.utils.writer import write_json
from src.integrations.geocode_util import get_structured_address

INPUT_PATH = "data/int_test_input/input_sample.json"
OUTPUT_PATH = "data/int_test_output/output.json"


def enrich_and_write():
    """
    Read input JSON, enrich with geocoded address, and write to JSON file
    """

    enriched_records = []

    for record in read_json(INPUT_PATH):
        partial_address = record.get("project_address") or None
        geocode = get_structured_address(partial_address)
        record.update(geocode)
        enriched_records.append(record)

    write_json(enriched_records, OUTPUT_PATH)


with DAG(
    dag_id="etl_geocode_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["etl", "geocode"],
) as dag:

    enrich_task = PythonOperator(
        task_id="enrich_and_write",
        python_callable=enrich_and_write
    )

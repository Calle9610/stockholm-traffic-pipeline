import os
import sys
from prefect import flow, task
from dotenv import load_dotenv

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.extract.trv_client import fetch_traffic
from src.transform.normalize import normalize
from src.load.pg_writer import write_observations, refresh_materialized_views

load_dotenv()

@task(retries=3, retry_delay_seconds=20)
def extract_task():
    api_key = os.getenv("TRV_API_KEY")
    if not api_key:
        raise RuntimeError("TRV_API_KEY saknas i .env")
    return fetch_traffic(api_key, county="01")

@task
def transform_task(records):
    return normalize(records)

@task
def load_task(rows):
    n = write_observations(rows)
    refresh_materialized_views()
    return n

@flow(name="traffic_ingest")
def run_ingest():
    records = extract_task()
    rows = transform_task(records)
    inserted = load_task(rows)
    print(f"Inserted {inserted} observations")

if __name__ == "__main__":
    run_ingest()

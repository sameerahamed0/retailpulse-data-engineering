import os
from google.cloud import bigquery

PROJECT_ID = os.getenv("GCP_PROJECT_ID")

if not PROJECT_ID:
    raise ValueError("Please set the GCP_PROJECT_ID environment variable.")

client = bigquery.Client(project=PROJECT_ID)

print("Connected to Google BigQuery!")
print(f"Project ID: {PROJECT_ID}")

for dataset in client.list_datasets():
    print(f"Dataset: {dataset.dataset_id}")

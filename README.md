# RetailPulse – E-Commerce Data Engineering Pipeline

RetailPulse is an end-to-end data engineering project built using the Brazilian Olist E-Commerce Public Dataset. It transforms raw transactional data into structured, analytics-ready datasets through a Bronze–Silver–Gold architecture.

The project demonstrates practical data engineering workflows including data investigation, transformation, data quality validation, dimensional modelling, financial reconciliation, and Google BigQuery connectivity.

## Project Objectives

- Build a structured data processing pipeline.
- Transform raw e-commerce data into analytics-ready datasets.
- Implement data quality checks and validation rules.
- Develop fact and dimension tables for analytical workloads.
- Verify financial consistency across data layers.
- Explore Google BigQuery integration.

## Architecture

```text
       OLIST RAW DATASETS
               |
               v
       +---------------+
       | BRONZE LAYER  |
       |  Raw CSV Data |
       +---------------+
               |
               v
       +---------------+
       | SILVER LAYER  |
       | Cleaned Data  |
       |  Parquet Files|
       +---------------+
               |
               v
       +---------------+
       |  GOLD LAYER   |
       | Fact Tables   |
       | Dimensions    |
       | Business KPIs |
       +---------------+
               |
               v
       DATA VALIDATION
               |
               v
    FINANCIAL RECONCILIATION
               |
               v
      ANALYTICS-READY DATA
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data transformation and analysis |
| PyArrow | Parquet processing |
| Apache Parquet | Columnar data storage |
| Google BigQuery | Cloud data warehouse connectivity |
| Git & GitHub | Version control |

## Dataset

This project uses the Brazilian E-Commerce Public Dataset by Olist.

Dataset source: [Olist Brazilian E-Commerce Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains information about customers, orders, products, sellers, payments, reviews, and geolocation.

Raw dataset files are excluded from this repository to avoid uploading large data files. Download the dataset separately and place the CSV files inside `data/bronze/`.

## Data Engineering Workflow

### 1. Bronze Layer – Raw Data

- Stores source CSV datasets.
- Preserves the original transactional data.
- Acts as the initial ingestion layer.

### 2. Silver Layer – Data Transformation

- Cleans and transforms raw datasets.
- Handles missing values and duplicate records.
- Validates relationships between datasets.
- Converts processed data into Parquet format.

### 3. Gold Layer – Analytics Modelling

Creates analytics-ready datasets:

**Dimension**
- `dim_customers`

**Fact Tables**
- `fact_orders`
- `fact_order_items`

Includes:
- Order-level payment aggregation.
- Item-level sales aggregation.
- Delivery duration metrics.
- Late delivery identification.
- Delivery exception detection.

### 4. Data Quality & Validation

The project includes validation scripts for:

- Duplicate record investigation.
- Primary and foreign key relationships.
- Silver-layer data validation.
- Gold-layer data validation.
- Review key validation.
- Missing payment investigation.

### 5. Financial Reconciliation

The financial reconciliation process compares the total payment value in the Silver layer against the aggregated payment value in the Gold order fact table.

Validation condition:

```python
assert abs(silver_total - gold_total) < 0.01
```

This ensures that financial values remain consistent across transformation layers.

## Project Structure

```text
retailpulse/
│
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── src/
│   ├── inspect_data.py
│   ├── transform_customers.py
│   ├── transform_orders.py
│   ├── transform_order_items.py
│   ├── transform_payments.py
│   ├── build_gold.py
│   ├── validate_silver.py
│   ├── validate_gold.py
│   ├── validate_review_keys.py
│   ├── reconcile_gold.py
│   └── investigation scripts
│
├── requirements.txt
├── test_bigquery.py
└── README.md
```

## Setup & Installation

Clone the repository:

```bash
git clone https://github.com/sameerahamed0/retailpulse-data-engineering.git

cd retailpulse-data-engineering
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Linux / Cloud Shell:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Pipeline

1. Download the Olist dataset and place the CSV files inside `data/bronze/`.
2. Run the source inspection and investigation scripts as required.
3. Execute the Silver transformation scripts.
4. Run Silver-layer validation.
5. Build the Gold layer.
6. Run Gold-layer validation.
7. Execute financial reconciliation.

Example:

```bash
python src/inspect_data.py

python src/transform_customers.py
python src/transform_orders.py
python src/transform_order_items.py
python src/transform_payments.py

python src/validate_silver.py

python src/build_gold.py

python src/validate_gold.py

python src/reconcile_gold.py
```

Run scripts from the project root directory. The pipeline expects the required Bronze input files and their dependent Silver outputs to exist.

## Google BigQuery Connectivity

The repository includes a BigQuery connectivity test.

Configure the GCP project ID:

```bash
export GCP_PROJECT_ID="your-gcp-project-id"
```

Authenticate using Google Cloud Application Default Credentials and ensure the account has permission to list BigQuery datasets.

Run:

```bash
python test_bigquery.py
```

This script verifies BigQuery client connectivity and lists accessible datasets. It is a connectivity test, not yet a complete automated Gold-layer upload pipeline.

## Key Engineering Outcomes

- Implemented a multi-layer data processing architecture.
- Developed reusable Python transformation scripts.
- Used Parquet for structured analytical storage.
- Built fact and dimension tables.
- Implemented data integrity and validation checks.
- Achieved zero financial reconciliation difference in the tested pipeline run.
- Established Google BigQuery connectivity testing.

## Future Enhancements

- Apache Airflow workflow orchestration.
- dbt-based transformation and testing.
- Automated pipeline scheduling.
- Incremental data processing.
- BigQuery Gold-layer loading.
- CI/CD and automated testing.
- Data quality monitoring and observability.

## Author

**Sameer Ahamed S.**

GitHub: [@sameerahamed0](https://github.com/sameerahamed0)

---

*RetailPulse – Turning raw e-commerce transactions into trusted analytical data.*

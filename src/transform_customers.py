import pandas as pd
from pathlib import Path

BRONZE = Path("data/bronze")
SILVER = Path("data/silver")

input_file = BRONZE / "olist_customers_dataset.csv"
output_file = SILVER / "customers.parquet"

df = pd.read_csv(
    input_file,
    dtype={
        "customer_id": "string",
        "customer_unique_id": "string",
        "customer_zip_code_prefix": "string",
        "customer_city": "string",
        "customer_state": "string"
    }
)

initial_rows = len(df)

text_columns = [
    "customer_id",
    "customer_unique_id",
    "customer_city",
    "customer_state"
]

for column in text_columns:
    df[column] = df[column].str.strip()

df["customer_zip_code_prefix"] = (
    df["customer_zip_code_prefix"].str.strip()
)

assert df["customer_id"].notna().all()
assert df["customer_id"].is_unique

assert df["customer_unique_id"].notna().all()
assert df["customer_zip_code_prefix"].notna().all()

df.to_parquet(output_file, index=False)

print("CUSTOMER TRANSFORMATION COMPLETE")
print(f"Bronze records: {initial_rows}")
print(f"Silver records: {len(df)}")
print(f"Removed records: {initial_rows - len(df)}")
print(f"Duplicate customer IDs: {df['customer_id'].duplicated().sum()}")
print(f"Missing values: {df.isnull().sum().sum()}")
print(f"Output: {output_file}")
print(f"Data types:\n{df.dtypes}")

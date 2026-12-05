import pandas as pd
from pathlib import Path

BRONZE = Path("data/bronze")
SILVER = Path("data/silver")

input_file = BRONZE / "olist_orders_dataset.csv"
output_file = SILVER / "orders.parquet"

df = pd.read_csv(input_file, dtype="string")

initial_rows = len(df)

df["order_id"] = df["order_id"].str.strip()
df["customer_id"] = df["customer_id"].str.strip()
df["order_status"] = df["order_status"].str.strip().str.lower()

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

assert df["order_id"].notna().all()
assert df["order_id"].is_unique
assert df["customer_id"].notna().all()
assert df["order_purchase_timestamp"].notna().all()

df.to_parquet(output_file, index=False)

print("ORDERS TRANSFORMATION COMPLETE")
print(f"Bronze records: {initial_rows}")
print(f"Silver records: {len(df)}")
print(f"Removed records: {initial_rows - len(df)}")
print(f"Duplicate order IDs: {df['order_id'].duplicated().sum()}")

print("\nMissing timestamps:")
print(df[date_columns].isnull().sum())

print("\nOrder status distribution:")
print(df["order_status"].value_counts())

print(f"\nOutput: {output_file}")
print(f"\nData types:\n{df.dtypes}")

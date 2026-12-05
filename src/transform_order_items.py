import pandas as pd
from pathlib import Path

BRONZE = Path("data/bronze")
SILVER = Path("data/silver")

input_file = BRONZE / "olist_order_items_dataset.csv"
output_file = SILVER / "order_items.parquet"

df = pd.read_csv(input_file)

initial_rows = len(df)

df["order_id"] = df["order_id"].str.strip()
df["product_id"] = df["product_id"].str.strip()
df["seller_id"] = df["seller_id"].str.strip()

df["shipping_limit_date"] = pd.to_datetime(
    df["shipping_limit_date"],
    errors="coerce"
)

df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["freight_value"] = pd.to_numeric(
    df["freight_value"],
    errors="coerce"
)

assert df["order_id"].notna().all()
assert df["product_id"].notna().all()
assert df["seller_id"].notna().all()

assert not df.duplicated(
    subset=["order_id", "order_item_id"]
).any()

assert (df["price"] >= 0).all()
assert (df["freight_value"] >= 0).all()

df.to_parquet(output_file, index=False)

print("ORDER ITEMS TRANSFORMATION COMPLETE")
print(f"Bronze records: {initial_rows}")
print(f"Silver records: {len(df)}")
print(f"Removed records: {initial_rows - len(df)}")

print(
    "Duplicate composite keys:",
    df.duplicated(subset=["order_id", "order_item_id"]).sum()
)

print("\nMissing values:")
print(df.isnull().sum())

print(f"\nOutput: {output_file}")

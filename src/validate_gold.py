import pandas as pd
from pathlib import Path

GOLD = Path("data/gold")

datasets = [
    "dim_customers.parquet",
    "fact_orders.parquet",
    "fact_order_items.parquet"
]

for file in datasets:
    df = pd.read_parquet(GOLD / file)

    print("\n" + "=" * 50)
    print("DATASET:", file)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Duplicate rows:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())

    print("\nColumn names:")
    print(df.columns.tolist())

orders = pd.read_parquet(GOLD / "fact_orders.parquet")

print("\n" + "=" * 50)
print("BUSINESS METRICS")

print("Total orders:", len(orders))
print("Total item sales:", orders["total_item_sales"].sum())
print("Total freight:", orders["total_freight"].sum())
print("Total payments:", orders["total_payment"].sum())
print("Delivered orders:", (orders["order_status"] == "delivered").sum())
print("Delivery exceptions:", orders["delivery_exception"].sum())

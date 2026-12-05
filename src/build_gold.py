
import pandas as pd
from pathlib import Path

SILVER = Path("data/silver")
GOLD = Path("data/gold")

GOLD.mkdir(parents=True, exist_ok=True)

customers = pd.read_parquet(SILVER / "customers.parquet")
orders = pd.read_parquet(SILVER / "orders.parquet")
items = pd.read_parquet(SILVER / "order_items.parquet")
payments = pd.read_parquet(SILVER / "payments.parquet")

# 1. Customer dimension

dim_customers = customers.copy()

assert dim_customers["customer_id"].is_unique

dim_customers.to_parquet(
    GOLD / "dim_customers.parquet",
    index=False
)

# 2. Aggregate order items

item_summary = (
    items.groupby("order_id")
    .agg(
        item_count=("order_item_id", "count"),
        total_item_sales=("price", "sum"),
        total_freight=("freight_value", "sum")
    )
    .reset_index()
)

# 3. Aggregate payments

payment_summary = (
    payments.groupby("order_id")
    .agg(
        payment_count=("payment_sequential", "count"),
        total_payment=("payment_value", "sum")
    )
    .reset_index()
)

# 4. Build order fact table

fact_orders = orders.merge(
    item_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

fact_orders = fact_orders.merge(
    payment_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

# 5. Add delivery metrics

fact_orders["delivery_days"] = (
    fact_orders["order_delivered_customer_date"]
    - fact_orders["order_purchase_timestamp"]
).dt.total_seconds() / 86400

fact_orders["delivery_exception"] = (
    (fact_orders["order_status"] == "delivered")
    & fact_orders["order_delivered_customer_date"].isna()
)

fact_orders["is_late"] = pd.Series(
    pd.NA,
    index=fact_orders.index,
    dtype="boolean"
)

valid_delivery = (
    fact_orders["order_delivered_customer_date"].notna()
    & fact_orders["order_estimated_delivery_date"].notna()
)

fact_orders.loc[valid_delivery, "is_late"] = (
    fact_orders.loc[valid_delivery, "order_delivered_customer_date"]
    > fact_orders.loc[valid_delivery, "order_estimated_delivery_date"]
)

# 6. Validate order fact

assert fact_orders["order_id"].is_unique
assert len(fact_orders) == len(orders)

fact_orders.to_parquet(
    GOLD / "fact_orders.parquet",
    index=False
)

# 7. Build order item fact

fact_order_items = items.merge(
    orders[[
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp"
    ]],
    on="order_id",
    how="left",
    validate="many_to_one"
)

assert len(fact_order_items) == len(items)

fact_order_items.to_parquet(
    GOLD / "fact_order_items.parquet",
    index=False
)

# 8. Print results

print("\nGOLD LAYER CREATED SUCCESSFULLY!")

for file in GOLD.glob("*.parquet"):
    df = pd.read_parquet(file)
    print(f"\n{file.name}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

print("\nDelivered-order exceptions:",
      fact_orders["delivery_exception"].sum())

print("Late deliveries:",
      fact_orders["is_late"].sum())

print("\nGold layer build completed!")

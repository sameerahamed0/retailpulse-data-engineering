import pandas as pd

orders = pd.read_parquet("data/gold/fact_orders.parquet")

missing_ids = orders.loc[
    orders["payment_count"].isna(),
    "order_id"
]

raw = pd.read_csv(
    "data/bronze/olist_order_payments_dataset.csv"
)

silver = pd.read_parquet("data/silver/payments.parquet")

print("Missing payment order IDs:")
print(missing_ids.to_string(index=False))

print("\nRaw payment records for these orders:")
raw_matches = raw[raw["order_id"].isin(missing_ids)]
print(raw_matches.to_string(index=False))

print("\nSilver payment records for these orders:")
silver_matches = silver[silver["order_id"].isin(missing_ids)]
print(silver_matches.to_string(index=False))

print("\nRaw matching records:", len(raw_matches))
print("Silver matching records:", len(silver_matches))

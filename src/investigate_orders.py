import pandas as pd

df = pd.read_parquet("data/silver/orders.parquet")

print("Missing values by column:")
print(df.isnull().sum())

print("\nOrder status distribution:")
print(df["order_status"].value_counts())

print("\nMissing delivery dates by order status:")
print(
    df.groupby("order_status")[
        ["order_approved_at",
         "order_delivered_carrier_date",
         "order_delivered_customer_date"]
    ].apply(lambda x: x.isnull().sum())
)

print("\nOrders with missing delivery timestamps:")
print(
    df[df["order_delivered_customer_date"].isna()]
    ["order_status"].value_counts()
)

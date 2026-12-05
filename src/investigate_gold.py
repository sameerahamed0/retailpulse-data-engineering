import pandas as pd

orders = pd.read_parquet("data/gold/fact_orders.parquet")

print("=" * 55)
print("MISSING VALUES BY COLUMN")
print("=" * 55)

print(orders.isnull().sum().sort_values(ascending=False))

print("\n" + "=" * 55)
print("MISSING ITEM AND PAYMENT AGGREGATIONS")
print("=" * 55)

print("Orders without item records:", orders["item_count"].isna().sum())
print("Orders without payment records:", orders["payment_count"].isna().sum())

print("\nMissing item records by status:")
print(
    orders[orders["item_count"].isna()]
    ["order_status"].value_counts()
)

print("\nMissing payment records by status:")
print(
    orders[orders["payment_count"].isna()]
    ["order_status"].value_counts()
)

print("\n" + "=" * 55)
print("REVENUE RECONCILIATION")
print("=" * 55)

items = pd.read_parquet("data/silver/order_items.parquet")
payments = pd.read_parquet("data/silver/payments.parquet")

print("Silver item sales:", items["price"].sum())
print("Gold item sales:", orders["total_item_sales"].sum())

print("Silver freight:", items["freight_value"].sum())
print("Gold freight:", orders["total_freight"].sum())

print("Silver payments:", payments["payment_value"].sum())
print("Gold payments:", orders["total_payment"].sum())

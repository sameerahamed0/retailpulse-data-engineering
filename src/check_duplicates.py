import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/bronze")

checks = {
    "olist_customers_dataset.csv": ["customer_id"],
    "olist_orders_dataset.csv": ["order_id"],
    "olist_products_dataset.csv": ["product_id"],
    "olist_sellers_dataset.csv": ["seller_id"],
    "olist_order_items_dataset.csv": ["order_id", "order_item_id"],
    "olist_order_payments_dataset.csv": ["order_id", "payment_sequential"],
    "olist_order_reviews_dataset.csv": ["review_id"],
    "product_category_name_translation.csv": ["product_category_name"]
}

for filename, keys in checks.items():
    df = pd.read_csv(DATA_DIR / filename)

    duplicate_count = df.duplicated(subset=keys).sum()

    print(f"\nDataset: {filename}")
    print(f"Key columns: {keys}")
    print(f"Total records: {len(df)}")
    print(f"Duplicate key records: {duplicate_count}")

orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")

print("\nOrder status distribution:")
print(orders["order_status"].value_counts(dropna=False))

payments = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")

print("\nPayment type distribution:")
print(payments["payment_type"].value_counts(dropna=False))

reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")

print("\nReview score distribution:")
print(reviews["review_score"].value_counts(dropna=False).sort_index())

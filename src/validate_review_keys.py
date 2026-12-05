import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/bronze")

reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")
orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")

print("REVIEW KEY VALIDATION")

print(
    "Duplicate (order_id, review_id) combinations:",
    reviews.duplicated(subset=["order_id", "review_id"]).sum()
)

print(
    "Duplicate order IDs in reviews:",
    reviews["order_id"].duplicated().sum()
)

print("\nREFERENTIAL INTEGRITY")

orphan_reviews = reviews[
    ~reviews["order_id"].isin(orders["order_id"])
]

print("Reviews without a matching order:", len(orphan_reviews))

print("\nFINAL REVIEW STATISTICS")
print("Total review records:", len(reviews))
print("Unique review IDs:", reviews["review_id"].nunique())
print("Unique order IDs:", reviews["order_id"].nunique())

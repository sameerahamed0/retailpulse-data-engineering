import pandas as pd
from pathlib import Path

SILVER = Path("data/silver")

datasets = [
    "customers.parquet",
    "orders.parquet",
    "order_items.parquet",
    "payments.parquet"
]

for file in datasets:
    df = pd.read_parquet(SILVER / file)

    print("\n" + "=" * 50)
    print("DATASET:", file)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())
    print("\nSchema:")
    print(df.dtypes)

import pandas as pd
from pathlib import Path

file_path = Path("data/bronze/olist_order_payments_dataset.csv")

df = pd.read_csv(file_path)

print("Payment installment distribution:")
print(df["payment_installments"].value_counts().sort_index())

print("\nRecords with installments below 1:")

invalid = df[df["payment_installments"] < 1]

print("Invalid records:", len(invalid))
print(invalid.to_string(index=False))

print("\nPayment types of invalid records:")
print(invalid["payment_type"].value_counts())

print("\nPayment value statistics:")
print(invalid["payment_value"].describe())

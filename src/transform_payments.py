import pandas as pd
from pathlib import Path

BRONZE = Path("data/bronze")
SILVER = Path("data/silver")

SILVER.mkdir(parents=True, exist_ok=True)

input_file = BRONZE / "olist_order_payments_dataset.csv"
output_file = SILVER / "payments.parquet"

df = pd.read_csv(input_file)

initial_rows = len(df)

df["order_id"] = df["order_id"].astype("string").str.strip()
df["payment_type"] = df["payment_type"].astype("string").str.strip().str.lower()

df["payment_value"] = pd.to_numeric(
    df["payment_value"], errors="coerce"
)

df["payment_installments"] = pd.to_numeric(
    df["payment_installments"], errors="coerce"
)

df = df.dropna(
    subset=[
        "order_id",
        "payment_type",
        "payment_value",
        "payment_installments"
    ]
)

df = df[
    (df["payment_value"] >= 0) &
    (df["payment_installments"] >= 0)
].copy()

df["installments_zero_flag"] = (
    df["payment_installments"] == 0
)

df["payment_installments"] = (
    df["payment_installments"].astype("int64")
)

df = df.drop_duplicates()

assert df["order_id"].notna().all()
assert df["payment_value"].ge(0).all()
assert df["payment_installments"].ge(0).all()

df.to_parquet(output_file, index=False)

print("Payment transformation completed!")
print("Initial rows:", initial_rows)
print("Final rows:", len(df))
print("Removed rows:", initial_rows - len(df))
print("Zero-installment records:", df["installments_zero_flag"].sum())
print("Output:", output_file)

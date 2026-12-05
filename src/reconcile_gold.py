import pandas as pd

payments = pd.read_parquet("data/silver/payments.parquet")
orders = pd.read_parquet("data/gold/fact_orders.parquet")

silver_total = payments["payment_value"].sum()
gold_total = orders["total_payment"].sum()

print("FINANCIAL RECONCILIATION")
print("-" * 40)
print(f"Silver payment total: R$ {silver_total:,.2f}")
print(f"Gold payment total:   R$ {gold_total:,.2f}")
print(f"Difference:           R$ {silver_total - gold_total:,.2f}")

print("\nPAYMENT QUALITY CHECK")
print("-" * 40)
print("Zero-installment records:",
      payments["installments_zero_flag"].sum())

print("Orders without payment records:",
      orders["payment_count"].isna().sum())

assert abs(silver_total - gold_total) < 0.01

print("\nRECONCILIATION PASSED!")

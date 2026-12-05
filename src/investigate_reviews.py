import pandas as pd
from pathlib import Path

file_path = Path("data/bronze/olist_order_reviews_dataset.csv")

df = pd.read_csv(file_path)

duplicates = df[df.duplicated(subset=["review_id"], keep=False)]

print("Total rows involved in duplicate review IDs:", len(duplicates))
print("Number of duplicated review IDs:", duplicates["review_id"].nunique())

print("\nDuplicate review ID frequency:")
print(
    duplicates["review_id"]
    .value_counts()
    .head(10)
)

print("\nDuplicate records sample:")
print(
    duplicates[
        [
            "review_id",
            "order_id",
            "review_score",
            "review_creation_date",
            "review_answer_timestamp"
        ]
    ].head(20).to_string(index=False)
)

print("\nDistinct values within duplicate review IDs:")

for column in ["order_id", "review_score", "review_creation_date"]:
    counts = duplicates.groupby("review_id")[column].nunique()
    print(f"{column}: {(counts > 1).sum()} duplicated IDs have conflicting values")

print("\nExact duplicate rows:")
print(df.duplicated().sum())

print("\nColumn differences within duplicated review IDs:")

columns_to_check = [
    "order_id",
    "review_score",
    "review_comment_title",
    "review_comment_message",
    "review_creation_date",
    "review_answer_timestamp"
]

for column in columns_to_check:
    counts = duplicates.groupby("review_id")[column].nunique(dropna=False)
    print(f"{column}: {(counts > 1).sum()} IDs have different values")

print("\nSample review IDs with multiple orders:")

sample_ids = duplicates["review_id"].drop_duplicates().head(5)

print(
    duplicates[duplicates["review_id"].isin(sample_ids)]
    [columns_to_check[:4]]
    .to_string(index=False)
)

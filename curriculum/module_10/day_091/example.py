import pandas as pd

df = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")

print(f"Date index: {isinstance(df.index, pd.DatetimeIndex)}")
print(f"In order: {df.index.is_monotonic_increasing}")
print(f"Duplicates: {df.index.has_duplicates}")
print(f"Columns: {list(df.columns)}")

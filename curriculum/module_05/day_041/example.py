import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

df["high_20"] = df["high"].rolling(20).max()
df["avg_vol"] = df["volume"].rolling(20).mean().shift(1)
df["rel_vol"] = df["volume"] / df["avg_vol"]

print(df[["high", "high_20"]].iloc[17:21])
print("Busiest days relative to normal:")
print(df["rel_vol"].sort_values(ascending=False).head(3).round(2))

import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

df["prev_close"] = df["close"].shift(1)
df["gap"] = df["open"] / df["prev_close"] - 1

print(df[["open", "prev_close", "gap"]].head(3))

largest = df.sort_values("gap", ascending=False).head(3)
print(largest["gap"])

print(df.groupby(df.index.year)["volume"].mean().round(0))

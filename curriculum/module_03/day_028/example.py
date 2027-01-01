import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

print(df.loc["2025-03-03":"2025-03-07", ["open", "close", "volume"]])

df["range"] = df["high"] - df["low"]
down_day = df["close"] < df["open"]
busy = df["volume"] > 100_000_000

print(f"Down days: {down_day.sum()}")
print(f"Busy down days: {len(df[down_day & busy])}")
print(f"Average range: {df['range'].mean():.2f}")

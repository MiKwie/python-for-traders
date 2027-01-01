import pandas as pd

aapl = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
btc = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]

both = pd.concat([aapl, btc], axis=1, keys=["AAPL", "BTC"], sort=True)

print(both.loc["2025-03-07":"2025-03-10"])
print(both.isna().sum())

aligned = both.dropna()
print(f"All dates: {len(both)}, shared dates: {len(aligned)}")

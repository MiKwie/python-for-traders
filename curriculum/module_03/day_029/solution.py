import pandas as pd

aapl = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
btc = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]
both = pd.concat([aapl, btc], axis=1, keys=["AAPL", "BTC"], sort=True)

missing_aapl = both["AAPL"].isna().sum()
aligned = both.dropna()
carried = both.ffill()

print(missing_aapl)
print(carried.head(4))

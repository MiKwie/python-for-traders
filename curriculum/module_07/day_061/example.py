import pandas as pd

close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]

average = close.rolling(200).mean()
volatility = close.pct_change().rolling(20).std() * 252 ** 0.5

ready = average.notna()
uptrend = close > average
calm = volatility < 0.20
want_long = ready & uptrend & calm

print(f"Days ready: {ready.sum()}")
print(f"Uptrend: {(uptrend & ready).sum()}")
print(f"Uptrend and calm: {want_long.sum()}")
print(f"Time in market: {want_long.sum() / ready.sum():.0%}")

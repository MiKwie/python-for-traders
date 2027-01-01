import pandas as pd


def dip_in_uptrend(close, fast=10, slow=100):
    uptrend = close > close.rolling(slow).mean()
    dip = close < close.rolling(fast).mean()
    return uptrend & dip


close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
print(dip_in_uptrend(close).sum())

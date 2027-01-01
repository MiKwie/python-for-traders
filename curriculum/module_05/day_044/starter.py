import pandas as pd


def rsi(close, period=14):
    return ...


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
forward = close.shift(-5) / close - 1

next_5 = ...

print(next_5)

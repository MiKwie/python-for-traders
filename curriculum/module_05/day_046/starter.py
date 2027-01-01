import pandas as pd


def bollinger(close, window=20, k=2):
    return ...


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(bollinger(close).tail(3))

import pandas as pd


def sma_distance(close, window):
    return ...


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(sma_distance(close, 50).tail(3))

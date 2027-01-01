import pandas as pd


def cagr(prices, periods=252):
    return ...


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(cagr(close))

import pandas as pd


def cagr(prices, periods=252):
    growth = prices.iloc[-1] / prices.iloc[0]
    n = len(prices) - 1
    return growth ** (periods / n) - 1


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(cagr(close))

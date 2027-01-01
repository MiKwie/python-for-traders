import pandas as pd


def tail_risk(returns, level=0.05):
    return ...


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(tail_risk(close.pct_change().dropna()))

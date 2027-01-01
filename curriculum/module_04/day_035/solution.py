import pandas as pd


def tail_risk(returns, level=0.05):
    var = returns.quantile(level)
    shortfall = returns[returns <= var].mean()
    return var, shortfall


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(tail_risk(close.pct_change().dropna()))

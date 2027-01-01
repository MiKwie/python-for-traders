import pandas as pd


def equity_curve(returns, capital=10_000):
    return capital * (1 + returns.fillna(0)).cumprod()


print(equity_curve(pd.Series([None, 0.10, -0.10])))

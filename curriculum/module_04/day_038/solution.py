import pandas as pd


def max_drawdown(prices):
    drawdown = prices / prices.cummax() - 1
    trough = drawdown.idxmin()
    peak = prices.loc[:trough].idxmax()
    return drawdown.min(), peak


print(max_drawdown(pd.Series([100, 120, 90, 130, 125], index=list("abcde"))))

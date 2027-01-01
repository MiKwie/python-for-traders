import pandas as pd


def longest_drawdown(prices):
    below = prices < prices.cummax()
    group = (~below).cumsum()
    return below.groupby(group).sum().max()


print(longest_drawdown(pd.Series([10, 9, 8, 11, 10, 12])))

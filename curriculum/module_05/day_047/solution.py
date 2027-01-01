import pandas as pd


def leader(prices, window):
    momentum = prices.pct_change(window).dropna()
    return momentum.idxmax(axis=1)


prices = pd.DataFrame({"A": [100.0, 101.0, 102.0, 110.0], "B": [50.0, 52.0, 53.0, 53.0]})
print(leader(prices, 2))

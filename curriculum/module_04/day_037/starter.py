import pandas as pd


def least_correlated(prices, name):
    return ...


prices = pd.DataFrame({
    "A": [100.0, 102.0, 101.0, 104.0],
    "B": [50.0, 51.0, 50.4, 52.1],
    "C": [20.0, 19.5, 19.9, 19.2],
})
print(least_correlated(prices, "A"))

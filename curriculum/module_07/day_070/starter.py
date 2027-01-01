import pandas as pd


def combine(signals, minimum):
    return ...


a = pd.Series([1, 1, 0, 0])
b = pd.Series([1, 0, 1, 0])
c = pd.Series([1, 0, 0, 0])
print(combine([a, b, c], 2).tolist())

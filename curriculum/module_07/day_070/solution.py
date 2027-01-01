import pandas as pd


def combine(signals, minimum):
    votes = pd.concat(signals, axis=1).sum(axis=1)
    return (votes >= minimum).astype(int)


a = pd.Series([1, 1, 0, 0])
b = pd.Series([1, 0, 1, 0])
c = pd.Series([1, 0, 0, 0])
print(combine([a, b, c], 2).tolist())

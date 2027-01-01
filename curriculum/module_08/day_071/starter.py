import pandas as pd


def backtest(close, signal):
    return ...


close = pd.Series([100.0, 110.0, 99.0, 108.9])
signal = pd.Series([1, 0, 1, 1])
print(backtest(close, signal))

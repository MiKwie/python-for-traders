import pandas as pd


def full_backtest(close, signal, bps=5):
    return ...


close = pd.Series([100.0, 110.0, 99.0, 99.0])
signal = pd.Series([1, 1, 0, 0])
print(full_backtest(close, signal, bps=100))

import pandas as pd


def equity_table(close, signal, bps):
    return ...


close = pd.Series([100.0, 110.0, 121.0, 121.0])
signal = pd.Series([1, 0, 0, 0])
print(equity_table(close, signal, 100))

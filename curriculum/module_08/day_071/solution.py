import pandas as pd


def backtest(close, signal):
    position = signal.shift(1).fillna(0)
    returns = close.pct_change().fillna(0)
    return pd.DataFrame({
        "position": position,
        "returns": returns,
        "strategy": position * returns,
    })


close = pd.Series([100.0, 110.0, 99.0, 108.9])
signal = pd.Series([1, 0, 1, 1])
print(backtest(close, signal))

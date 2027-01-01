import pandas as pd


def delay_test(close, signal, delays):
    results = {}
    returns = close.pct_change().fillna(0)
    for delay in delays:
        position = signal.shift(delay).fillna(0)
        results[delay] = (1 + position * returns).prod() - 1
    return results


close = pd.Series([100.0, 110.0, 121.0, 108.9])
signal = pd.Series([1, 1, 0, 0])
print(delay_test(close, signal, [1, 2]))

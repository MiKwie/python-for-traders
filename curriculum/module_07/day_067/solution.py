import pandas as pd


def simulate_short(bars, stop, target):
    for row in bars.itertuples():
        if row.open >= stop:
            return row.open, "gap"
        if row.high >= stop:
            return stop, "stop"
        if row.low <= target:
            return target, "target"
    return bars["close"].iloc[-1], "open"


bars = pd.DataFrame({
    "open": [100.0, 99.0], "high": [102.0, 100.0],
    "low": [98.0, 89.0], "close": [99.0, 90.0],
})
print(simulate_short(bars, stop=105, target=90))

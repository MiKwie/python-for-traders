import pandas as pd


def true_range(df):
    previous = df["close"].shift(1)
    parts = pd.concat([
        df["high"] - df["low"],
        (df["high"] - previous).abs(),
        (df["low"] - previous).abs(),
    ], axis=1)
    return parts.max(axis=1)


sample = pd.DataFrame({
    "high": [102.0, 110.0, 107.0],
    "low": [99.0, 106.0, 96.0],
    "close": [100.0, 108.0, 97.0],
})
print(true_range(sample))

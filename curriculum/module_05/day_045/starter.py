import pandas as pd


def true_range(df):
    return ...


sample = pd.DataFrame({
    "high": [102.0, 110.0, 107.0],
    "low": [99.0, 106.0, 96.0],
    "close": [100.0, 108.0, 97.0],
})
print(true_range(sample))

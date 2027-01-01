import numpy as np
import pandas as pd


def classify(close, fast=20, slow=50):
    fast_sma = close.rolling(fast).mean()
    slow_sma = close.rolling(slow).mean()
    up = (close > fast_sma) & (fast_sma > slow_sma)
    down = (close < fast_sma) & (fast_sma < slow_sma)
    return np.select([up, down], ["UP", "DOWN"], default="MIXED")


close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
print(pd.Series(classify(close)).value_counts())

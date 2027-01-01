import numpy as np
import pandas as pd


def vol_target_weight(returns, target, window=20, max_weight=1.5):
    vol = returns.rolling(window).std() * np.sqrt(252)
    return (target / vol).clip(upper=max_weight)


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(vol_target_weight(close.pct_change(), 0.15).tail(3))

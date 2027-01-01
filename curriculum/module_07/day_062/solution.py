import numpy as np
import pandas as pd


def momentum_signal(df, window=60):
    momentum = df["close"].pct_change(window)
    return np.sign(momentum).fillna(0).astype(int).rename("signal")


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(momentum_signal(df).value_counts())

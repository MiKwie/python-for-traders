import numpy as np
import pandas as pd


def momentum_signal(df, window=60):
    return ...


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(momentum_signal(df).value_counts())

import numpy as np
import pandas as pd


def classify(close, fast=20, slow=50):
    return ...


close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
print(pd.Series(classify(close)).value_counts())

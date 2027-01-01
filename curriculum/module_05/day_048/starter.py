import pandas as pd


def add_features(df, fast=20, slow=50):
    return ...


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(add_features(df).tail(2))
print(list(df.columns))

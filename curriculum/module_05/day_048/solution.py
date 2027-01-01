import pandas as pd


def add_features(df, fast=20, slow=50):
    result = df.copy()
    result["sma_fast"] = result["close"].rolling(fast).mean()
    result["sma_slow"] = result["close"].rolling(slow).mean()
    result["trend"] = result["sma_fast"] / result["sma_slow"] - 1
    return result


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(add_features(df).tail(2))
print(list(df.columns))

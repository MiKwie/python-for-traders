import pandas as pd


def range_position(df, window):
    return ...


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(range_position(df, 20).tail(3))

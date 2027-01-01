import pandas as pd


def range_position(df, window):
    top = df["high"].rolling(window).max()
    bottom = df["low"].rolling(window).min()
    return (df["close"] - bottom) / (top - bottom)


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(range_position(df, 20).tail(3))

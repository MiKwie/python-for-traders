import pandas as pd


def overlay_data(close, start, windows):
    return ...


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(overlay_data(close, "2025-01-01", [20, 50]).head(3))

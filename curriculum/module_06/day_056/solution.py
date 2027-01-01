import pandas as pd


def overlay_data(close, start, windows):
    table = pd.DataFrame({"close": close})
    for n in windows:
        table[f"sma_{n}"] = close.rolling(n).mean()
    return table.loc[start:]


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(overlay_data(close, "2025-01-01", [20, 50]).head(3))

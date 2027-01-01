import pandas as pd


def bollinger(close, window=20, k=2):
    middle = close.rolling(window).mean()
    width = close.rolling(window).std(ddof=0)
    upper = middle + k * width
    lower = middle - k * width
    return pd.DataFrame({
        "middle": middle,
        "upper": upper,
        "lower": lower,
        "percent_b": (close - lower) / (upper - lower),
    })


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
print(bollinger(close).tail(3))

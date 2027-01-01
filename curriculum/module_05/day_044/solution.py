import pandas as pd


def rsi(close, period=14):
    change = close.diff()
    gain = change.clip(lower=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    loss = -change.clip(upper=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    return 100 - 100 / (1 + gain / loss)


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
forward = close.shift(-5) / close - 1

next_5 = forward[rsi(close) < 30].mean()

print(next_5)

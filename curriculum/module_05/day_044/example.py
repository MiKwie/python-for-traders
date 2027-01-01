import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
period = 14

change = close.diff()
gain = change.clip(lower=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
loss = -change.clip(upper=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
rsi = 100 - 100 / (1 + gain / loss)

print(f"Latest RSI: {rsi.iloc[-1]:.1f}")
print(f"Days above 70: {(rsi > 70).sum()}")
print(f"Days below 30: {(rsi < 30).sum()}")
print(f"Lowest: {rsi.min():.1f} on {rsi.idxmin():%Y-%m-%d}")

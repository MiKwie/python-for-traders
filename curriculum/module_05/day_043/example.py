import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]

sma = close.rolling(20).mean()
ema = close.ewm(span=20, adjust=False).mean()

table = pd.concat([close, sma, ema], axis=1, keys=["close", "sma", "ema"])
print(table.loc["2025-04-02":"2025-04-09"].round(2))

macd = close.ewm(span=12, adjust=False).mean() - close.ewm(span=26, adjust=False).mean()
print(f"Latest MACD: {macd.iloc[-1]:.2f}")

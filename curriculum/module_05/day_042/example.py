import pandas as pd

close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]

sma_50 = close.rolling(50).mean()
sma_200 = close.rolling(200).mean()

valid = sma_200.notna()
above = close[valid] > sma_200[valid]

print(f"Days with a valid 200-day average: {valid.sum()}")
print(f"Share of days above it: {above.mean():.0%}")
print(f"Latest close: {close.iloc[-1]:.0f}")
print(f"Latest SMA 50 / 200: {sma_50.iloc[-1]:.0f} / {sma_200.iloc[-1]:.0f}")

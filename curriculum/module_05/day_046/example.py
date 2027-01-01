import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]

middle = close.rolling(20).mean()
width = close.rolling(20).std(ddof=0)
upper = middle + 2 * width
lower = middle - 2 * width

valid = middle.notna()
inside = (close[valid] >= lower[valid]) & (close[valid] <= upper[valid])
print(f"Closes inside the bands: {inside.mean():.1%}")

bandwidth = (upper - lower) / middle
print(f"Tightest squeeze: {bandwidth.min():.1%} on {bandwidth.idxmin():%Y-%m-%d}")
print(f"Widest bands: {bandwidth.max():.1%} on {bandwidth.idxmax():%Y-%m-%d}")

import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

print(df.head(3))
print(df.shape)

close = df["close"]
print(f"Average close: {close.mean():.2f}")
print(f"Highest close: {close.max():.2f} on {close.idxmax():%Y-%m-%d}")
print(f"Last close: {close.iloc[-1]:.2f}")

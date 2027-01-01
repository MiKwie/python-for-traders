import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

df["change"] = df["close"].diff()
by_weekday = df.groupby(df.index.dayofweek)["change"].mean()

print(by_weekday)

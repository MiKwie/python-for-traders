import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

top = df["high"].max()
bottom = df["low"].min()
days = len(df)

print(top, bottom, days)

import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

df["body"] = df["close"] - df["open"]
year = df.loc["2024"]
strong = year[year["body"] > 4]

print(strong)

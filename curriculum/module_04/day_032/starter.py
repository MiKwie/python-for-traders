import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

# Add the change column
by_weekday = ...

print(by_weekday)

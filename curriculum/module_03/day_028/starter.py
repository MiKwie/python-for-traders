import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

# Add the body column
# Then build the filtered table
strong = ...

print(strong)

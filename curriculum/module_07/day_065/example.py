import pandas as pd

series = []
names = ["aapl", "sp500", "gold", "btcusd"]
for name in names:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    series.append(df["close"])
prices = pd.concat(series, axis=1, keys=names, sort=True).dropna()

momentum = prices.pct_change(60)
chosen = (momentum.rank(axis=1, ascending=False) <= 2) & (momentum > 0)
weights = chosen.astype(float) / 2

month = pd.Series(prices.index.to_period("M"), index=prices.index)
is_last = month != month.shift(-1)
monthly = weights[is_last]

print(monthly.tail(4))
print("Average weight:")
print(monthly.mean().round(2))

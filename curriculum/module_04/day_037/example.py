import pandas as pd

series = []
names = ["aapl", "sp500", "gold", "btcusd"]
for name in names:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    series.append(df["close"])

prices = pd.concat(series, axis=1, keys=names, sort=True).dropna()
returns = prices.pct_change().dropna()

print(returns.corr().round(2))
print(f"AAPL/SPX using prices: {prices['aapl'].corr(prices['sp500']):.2f}")
print(f"AAPL/SPX using returns: {returns['aapl'].corr(returns['sp500']):.2f}")

rolling = returns["aapl"].rolling(60).corr(returns["sp500"])
print(f"60-day range: {rolling.min():.2f} to {rolling.max():.2f}")

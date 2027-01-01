import pandas as pd

series = []
names = ["aapl", "sp500", "gold", "btcusd"]
for name in names:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    series.append(df["close"])
prices = pd.concat(series, axis=1, keys=names, sort=True).dropna()

momentum = prices.pct_change(60)
volatility = prices.pct_change().rolling(60).std()

latest = pd.DataFrame({
    "momentum": momentum.iloc[-1],
    "risk_adjusted": (momentum / volatility).iloc[-1],
})
latest["rank"] = latest["risk_adjusted"].rank(ascending=False)
print(latest.round(2))

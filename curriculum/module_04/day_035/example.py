import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
returns = close.pct_change().dropna()

print(returns.describe().round(4))
print(f"Skew: {returns.skew():.2f}")
print(f"Excess kurtosis: {returns.kurt():.2f}")

extreme = returns.abs() > 3 * returns.std()
print(f"Days beyond 3 standard deviations: {extreme.sum()}")
print(f"A normal distribution predicts about: {0.0027 * len(returns):.0f}")

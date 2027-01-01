import pandas as pd

aapl = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
spx = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
prices = pd.concat([aapl, spx], axis=1, keys=["AAPL", "SPX"]).dropna()

returns = prices.pct_change().dropna()
growth = (1 + returns).cumprod()

print(growth.tail(2).round(3))

n = len(returns)
cagr = growth.iloc[-1] ** (252 / n) - 1
print("CAGR:")
print(cagr.round(4))

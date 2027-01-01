import matplotlib.pyplot as plt
import pandas as pd

aapl = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
spx = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
returns = pd.concat([aapl, spx], axis=1, keys=["AAPL", "SPX"]).dropna().pct_change().fillna(0)

equity = 100_000 * (1 + returns).cumprod()

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(equity.index, equity["AAPL"], label="Buy and hold AAPL")
ax.plot(equity.index, equity["SPX"], label="S&P 500", color="gray")
ax.fill_between(equity.index, equity["AAPL"], equity["SPX"],
                where=equity["AAPL"] > equity["SPX"], alpha=0.2)
ax.set_title("Growth of 100,000 USD (price only, no dividends)")
ax.set_ylabel("USD")
ax.legend()

print(equity.iloc[-1].round(0))

import numpy as np
import pandas as pd

yields = pd.read_csv("data/treasury.csv", parse_dates=["date"], index_col="date")["us3m"]
risk_free = yields.mean() / 100
print(f"Average 3-month T-bill yield: {risk_free:.2%}")

for name in ["aapl", "sp500"]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    returns = close.pct_change().dropna()
    excess = returns - risk_free / 252
    sharpe = excess.mean() / excess.std() * np.sqrt(252)
    error = np.sqrt(252 / len(returns))
    print(f"{name}: Sharpe {sharpe:.2f}, "
          f"rough 95% range {sharpe - 2 * error:.1f} to {sharpe + 2 * error:.1f}")

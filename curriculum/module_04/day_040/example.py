import numpy as np
import pandas as pd

rows = []
for name, periods in [("aapl", 252), ("sp500", 252), ("gold", 252), ("btcusd", 365)]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    returns = close.pct_change().dropna()
    rows.append({
        "asset": name,
        "cagr": (close.iloc[-1] / close.iloc[0]) ** (periods / len(returns)) - 1,
        "vol": returns.std() * np.sqrt(periods),
        "max_dd": (close / close.cummax() - 1).min(),
        "var_5": returns.quantile(0.05),
    })

report = pd.DataFrame(rows).set_index("asset")
print(report.round(3))

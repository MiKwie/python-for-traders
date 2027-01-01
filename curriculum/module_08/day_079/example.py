import numpy as np
import pandas as pd

close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
returns = close.pct_change().fillna(0)


def sharpe(series):
    if series.std() == 0:
        return 0.0
    return series.mean() / series.std() * np.sqrt(252)


rows = []
for window in [10, 20, 50, 100, 150]:
    signal = (close > close.rolling(window).mean()).astype(int)
    position = signal.shift(1).fillna(0)
    net = position * returns - position.diff().abs().fillna(0) * 5 / 10_000
    rows.append({
        "window": window,
        "in_sample": sharpe(net.loc[:"2024-12-31"]),
        "out_sample": sharpe(net.loc["2025-01-01":]),
    })

table = pd.DataFrame(rows).set_index("window")
print(table.round(2))

best = table["in_sample"].idxmax()
print(f"Chosen in-sample: {best}")
print(f"In-sample Sharpe: {table.loc[best, 'in_sample']:.2f}")
print(f"Out-of-sample Sharpe: {table.loc[best, 'out_sample']:.2f}")

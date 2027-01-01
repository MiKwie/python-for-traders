import numpy as np
import pandas as pd


def run(close, signal, bps=5):
    position = signal.shift(1).fillna(0)
    turnover = position.diff().abs().fillna(0)
    net = position * close.pct_change().fillna(0) - turnover * bps / 10_000
    equity = (1 + net).cumprod()
    return {
        "return": equity.iloc[-1] - 1,
        "sharpe": net.mean() / net.std() * np.sqrt(252),
        "max_dd": (equity / equity.cummax() - 1).min(),
        "trades": int(turnover.sum()),
    }


for name in ["aapl", "gold"]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    strategies = {
        "hold": pd.Series(1, index=close.index),
        "cross 20/50": (close.rolling(20).mean() > close.rolling(50).mean()).astype(int),
        "above 100": (close > close.rolling(100).mean()).astype(int),
    }
    rows = {}
    for label, signal in strategies.items():
        rows[label] = run(close, signal)
    print(name.upper())
    print(pd.DataFrame(rows).T.round(2))

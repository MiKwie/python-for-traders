import numpy as np
import pandas as pd


def crossover(df, fast=20, slow=50):
    return (df["close"].rolling(fast).mean() > df["close"].rolling(slow).mean()).astype(int)


def momentum(df, window=60):
    return (df["close"].pct_change(window) > 0).astype(int)


def breakout(df, entry_n=20, exit_n=10):
    signal = pd.Series(float("nan"), index=df.index)
    signal[df["close"] > df["high"].rolling(entry_n).max().shift(1)] = 1
    signal[df["close"] < df["low"].rolling(exit_n).min().shift(1)] = 0
    return signal.ffill().fillna(0).astype(int)


library = {"crossover": crossover, "momentum": momentum, "breakout": breakout}
rows = []
for market in ["aapl", "gold", "btcusd"]:
    df = pd.read_csv(f"data/{market}.csv", parse_dates=["date"], index_col="date")
    for name, strategy in library.items():
        signal = strategy(df)
        rows.append({
            "market": market, "strategy": name,
            "entries": (signal.diff() == 1).sum(),
            "exposure": round(signal.mean(), 2),
        })

print(pd.DataFrame(rows).to_string(index=False))

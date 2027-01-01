import pandas as pd


def crossover_signal(df, fast=20, slow=50):
    fast_sma = df["close"].rolling(fast).mean()
    slow_sma = df["close"].rolling(slow).mean()
    return (fast_sma > slow_sma).astype(int)


def count_entries(signal):
    change = signal.diff().fillna(signal)
    return (change == 1).sum()


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(count_entries(crossover_signal(df)))

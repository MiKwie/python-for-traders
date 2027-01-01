import pandas as pd


def crossover_signal(df, fast=20, slow=50):
    return ...


def count_entries(signal):
    return ...


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
print(count_entries(crossover_signal(df)))

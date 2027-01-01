import pandas as pd


def always_long(df):
    return pd.Series(1, index=df.index, name="signal")


def above_average(df, window=100):
    average = df["close"].rolling(window).mean()
    return (df["close"] > average).astype(int).rename("signal")


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
strategies = {"always_long": always_long, "above_average": above_average}

for name, strategy in strategies.items():
    signal = strategy(df)
    valid = signal.isin([-1, 0, 1]).all()
    print(f"{name}: valid {valid}, long {(signal == 1).mean():.0%} of days")

import pandas as pd


def breakout_signal(df, entry_n=20, exit_n=10):
    upper = df["high"].rolling(entry_n).max().shift(1)
    lower = df["low"].rolling(exit_n).min().shift(1)
    signal = pd.Series(float("nan"), index=df.index)
    signal[df["close"] > upper] = 1
    signal[df["close"] < lower] = 0
    return signal.ffill().fillna(0).astype(int)


for name in ["gold", "btcusd"]:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    signal = breakout_signal(df)
    entries = (signal.diff() == 1).sum()
    print(f"{name}: {entries} entries, in the market {signal.mean():.0%} of days")

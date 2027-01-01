import pandas as pd


def total(series):
    return (1 + series).prod() - 1


for name in ["aapl", "btcusd"]:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    signal = (df["close"].rolling(20).mean() > df["close"].rolling(50).mean()).astype(int)
    returns = df["close"].pct_change().fillna(0)
    overnight = (df["open"] / df["close"].shift(1) - 1).fillna(0)
    intraday = df["close"] / df["open"] - 1

    same_close = signal.shift(1).fillna(0) * returns
    held_overnight = signal.shift(2).fillna(0) * overnight
    held_intraday = signal.shift(1).fillna(0) * intraday
    next_open = (1 + held_overnight) * (1 + held_intraday) - 1
    next_close = signal.shift(2).fillna(0) * returns

    print(name.upper())
    print(f"  Same close: {total(same_close):.1%}")
    print(f"  Next open:  {total(next_open):.1%}")
    print(f"  Next close: {total(next_close):.1%}")

import pandas as pd

close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
returns = close.pct_change().fillna(0)

for window in [5, 20, 100]:
    signal = (close > close.rolling(window).mean()).astype(int)
    position = signal.shift(1).fillna(0)
    turnover = position.diff().abs().fillna(0)
    gross = position * returns
    print(f"SMA {window}: {turnover.sum():.0f} trades")
    for bps in [0, 5, 20]:
        net = gross - turnover * bps / 10_000
        print(f"  {bps:>2} bp: {(1 + net).prod() - 1:.1%}")

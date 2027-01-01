import pandas as pd

for name in ["aapl", "btcusd"]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    drawdown = close / close.cummax() - 1
    worst = drawdown.min()

    print(name.upper())
    print(f"  Maximum drawdown: {worst:.1%} on {drawdown.idxmin():%Y-%m-%d}")
    print(f"  Gain needed to recover: {1 / (1 + worst) - 1:.1%}")
    print(f"  Days below a previous high: {(drawdown < 0).mean():.0%}")

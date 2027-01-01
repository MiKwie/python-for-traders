import matplotlib.pyplot as plt
import pandas as pd

close = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]
drawdown = close / close.cummax() - 1
worst = drawdown.idxmin()

fig, (top, bottom) = plt.subplots(2, 1, figsize=(9, 5), sharex=True, height_ratios=[2, 1])
top.plot(close.index, close)
top.set_title("Bitcoin: price and drawdown")
top.set_ylabel("USDT")
bottom.fill_between(drawdown.index, drawdown * 100, 0, color="tab:red", alpha=0.4)
bottom.scatter([worst], [drawdown.min() * 100], color="darkred")
bottom.set_ylabel("Drawdown %")

print(f"Worst: {drawdown.min():.1%} on {worst:%Y-%m-%d}")

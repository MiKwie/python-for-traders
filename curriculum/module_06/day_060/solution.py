import matplotlib.pyplot as plt
import pandas as pd


def two_panel(close, title):
    fig, axes = plt.subplots(2, 1, figsize=(9, 5), sharex=True)
    drawdown = (close / close.cummax() - 1) * 100
    axes[0].plot(close.index, close)
    axes[0].set_title(title)
    axes[1].plot(drawdown.index, drawdown, color="tab:red")
    axes[1].set_ylabel("Drawdown %")
    return fig


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
fig = two_panel(close, "AAPL")

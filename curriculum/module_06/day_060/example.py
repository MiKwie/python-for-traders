import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def market_report(close, title):
    vol = close.pct_change().rolling(20).std() * np.sqrt(252) * 100
    drawdown = (close / close.cummax() - 1) * 100

    fig, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True, height_ratios=[3, 1, 1])
    axes[0].plot(close.index, close, label="Close")
    axes[0].plot(close.index, close.rolling(50).mean(), label="SMA 50")
    axes[0].set_title(title)
    axes[0].legend()
    axes[1].fill_between(drawdown.index, drawdown, 0, color="tab:red", alpha=0.4)
    axes[1].set_ylabel("Drawdown %")
    axes[2].plot(vol.index, vol, color="tab:orange")
    axes[2].set_ylabel("20d vol %")
    fig.tight_layout()
    return fig


close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
fig = market_report(close, "Gold futures (USD per ounce), Yahoo Finance")
print(f"{close.index[0]:%Y-%m-%d} to {close.index[-1]:%Y-%m-%d}")

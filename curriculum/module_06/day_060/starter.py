import matplotlib.pyplot as plt
import pandas as pd


def two_panel(close, title):
    fig, axes = plt.subplots(2, 1, figsize=(9, 5), sharex=True)
    # Draw the close on axes[0] and the drawdown in percent on axes[1]
    return fig


close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
fig = two_panel(close, "AAPL")

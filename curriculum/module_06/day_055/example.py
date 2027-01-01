import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date").loc["2025-03":"2025-06"]
colors = np.where(df["close"] >= df["open"], "tab:green", "tab:red")

fig, (top, bottom) = plt.subplots(2, 1, figsize=(9, 5), sharex=True, height_ratios=[3, 1])
top.plot(df.index, df["close"])
top.set_title("AAPL price and volume")
top.set_ylabel("USD")

bottom.bar(df.index, df["volume"] / 1_000_000, color=colors)
bottom.set_ylabel("Millions")

print(f"Average volume: {df['volume'].mean() / 1e6:.1f} million shares")

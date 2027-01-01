import matplotlib.pyplot as plt
import pandas as pd

series = []
names = ["aapl", "sp500", "gold"]
for name in names:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    series.append(df["close"])
prices = pd.concat(series, axis=1, keys=names, sort=True).dropna()
rebased = prices / prices.iloc[0] * 100

fig, ax = plt.subplots(figsize=(9, 4.5))
for name in names:
    ax.plot(rebased.index, rebased[name], label=name.upper())
ax.axhline(100, color="gray", linestyle="--", linewidth=1)
ax.set_title("Growth of 100")
ax.set_ylabel("Rebased value")
ax.legend()

print(rebased.iloc[-1].round(1))

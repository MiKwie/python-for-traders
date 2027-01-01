import matplotlib.pyplot as plt
import pandas as pd

close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
bps = 10

signal = (close.rolling(5).mean() > close.rolling(20).mean()).astype(int)
position = signal.shift(1).fillna(0)
returns = close.pct_change().fillna(0)
turnover = position.diff().abs().fillna(0)

gross = position * returns
net = gross - turnover * bps / 10_000

equity = pd.DataFrame({"gross": gross, "net": net, "hold": returns}).iloc[20:]
equity = (1 + equity).cumprod()

fig, ax = plt.subplots(figsize=(9, 4.5))
for name, color in [("hold", "gray"), ("gross", "tab:blue"), ("net", "tab:orange")]:
    ax.plot(equity.index, equity[name], label=name, color=color)
ax.set_title(f"Gold, 5/20 crossover, {bps} bp per trade")
ax.set_ylabel("Growth of 1")
ax.legend()

print(equity.iloc[-1].round(3))
print(f"Position changes: {turnover.sum():.0f}")

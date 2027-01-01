import matplotlib.pyplot as plt
import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(close.index, close, color="tab:blue")
ax.set_title("AAPL daily close, 2023-2025")
ax.set_ylabel("USD")
ax.grid(alpha=0.3)

print(f"Plotted {len(close)} closes")

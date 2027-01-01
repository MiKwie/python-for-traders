import matplotlib.pyplot as plt
import pandas as pd

close = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(close.index, close)
ax.set_title("Gold futures")
ax.set_ylabel("USD per ounce")

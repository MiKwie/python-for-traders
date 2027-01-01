import numpy as np
import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
close = df["close"].to_numpy()

returns = close[1:] / close[:-1] - 1
direction = np.where(returns > 0, 1, -1)

print(f"Number of returns: {len(returns)}")
print(f"Mean: {np.mean(returns):.4%}")
print(f"Standard deviation: {np.std(returns, ddof=1):.4%}")
print(f"Up days: {np.sum(direction == 1)}")

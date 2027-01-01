import numpy as np
import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]

simple = close.pct_change()
log = np.log(close / close.shift(1))

print(pd.concat([simple, log], axis=1, keys=["simple", "log"]).head(3))

total = close.iloc[-1] / close.iloc[0] - 1
print(f"True total return: {total:.2%}")
print(f"Sum of simple returns: {simple.sum():.2%}")
print(f"From summed log returns: {np.exp(log.sum()) - 1:.2%}")

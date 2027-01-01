import numpy as np
import pandas as pd

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
returns = close.pct_change()

# Rule: be long after an up day
signal = (returns > 0).astype(int)

wrong = (1 + signal * returns).prod() - 1
right = (1 + signal.shift(1) * returns).prod() - 1

print(f"Without shift (uses today's return to trade today): {wrong:,.0%}")
print(f"With shift: {right:.0%}")
print(f"Buy and hold: {close.iloc[-1] / close.iloc[0] - 1:.0%}")

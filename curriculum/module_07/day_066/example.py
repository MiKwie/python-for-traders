import numpy as np
import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
previous = df["close"].shift(1)
true_range = pd.concat([
    df["high"] - df["low"],
    (df["high"] - previous).abs(),
    (df["low"] - previous).abs(),
], axis=1).max(axis=1)
df["atr"] = true_range.ewm(alpha=1 / 14, adjust=False, min_periods=14).mean()

capital = 100_000
by_risk = np.floor(capital * 0.01 / (2 * df["atr"]))
by_cash = np.floor(capital / df["close"])
df["shares"] = np.minimum(by_risk, by_cash)

for day in ["2024-06-03", "2025-04-10", "2025-12-31"]:
    row = df.loc[day]
    print(f"{day}: ATR {row['atr']:.2f}, {row['shares']:.0f} shares, "
          f"{row['shares'] * row['close'] / capital:.0%} of capital")

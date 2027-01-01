import numpy as np
import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
daily_vol = df["close"].pct_change().rolling(20).std()

order = 200_000   # shares
impact = daily_vol * np.sqrt(order / df["volume"])

for day in ["2024-12-24", "2025-04-08", "2025-08-15"]:
    row = df.loc[day]
    buy_fill = row["close"] * (1 + impact[day])
    print(f"{day}: close {row['close']:.2f}, volume {row['volume'] / 1e6:.0f}m, "
          f"impact {impact[day] * 10_000:.1f} bp, buy fill {buy_fill:.2f}")

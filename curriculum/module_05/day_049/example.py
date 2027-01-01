import numpy as np
import pandas as pd

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
fast = df["close"].rolling(20).mean()
slow = df["close"].rolling(50).mean()

above = fast > slow
cross_up = above & ~above.shift(1, fill_value=False)

print(f"Days above (state): {above.sum()}")
print(f"Crosses up (event): {cross_up.sum()}")
print("Cross dates:")
for day in df.index[cross_up]:
    print(f"  {day:%Y-%m-%d}")

df["signal"] = np.where(above, 1, 0)
print(df["signal"].value_counts())

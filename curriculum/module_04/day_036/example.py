import numpy as np
import pandas as pd

for name, periods in [("aapl", 252), ("btcusd", 365)]:
    close = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")["close"]
    returns = close.pct_change()
    rolling = returns.rolling(20).std() * np.sqrt(periods)

    print(name.upper())
    print(f"  Full period: {returns.std() * np.sqrt(periods):.1%}")
    print(f"  Calmest 20 days: {rolling.min():.1%}")
    print(f"  Wildest 20 days: {rolling.max():.1%} ending {rolling.idxmax():%Y-%m-%d}")

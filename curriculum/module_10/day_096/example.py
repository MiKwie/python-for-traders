import pandas as pd

close = pd.Series([100.0, 104.0, 102.0, 107.0, 110.0])
returns = close.pct_change().fillna(0)

always_long = pd.Series(1, index=close.index)
position = always_long.shift(1).fillna(0)

strategy = (1 + position * returns).cumprod()
hold = (1 + returns).cumprod()

print(f"Strategy: {strategy.iloc[-1]:.4f}")
print(f"Hold:     {hold.iloc[-1]:.4f}")
print(f"Invariant holds: {abs(strategy.iloc[-1] - hold.iloc[-1]) < 1e-12}")

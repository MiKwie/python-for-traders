import numpy as np


def add_indicators(df, fast, slow):
    """Return a copy of df with trend and volatility columns."""
    return ...


# --- Try it ---
from research_kit import load_prices

features = add_indicators(load_prices("data/aapl.csv"), 20, 50)
print(features[["close", "sma_fast", "sma_slow", "vol_20", "ready"]].iloc[48:51].round(3))

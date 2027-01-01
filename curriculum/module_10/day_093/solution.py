import numpy as np


def add_indicators(df, fast, slow):
    """Return a copy of df with trend and volatility columns."""
    out = df.copy()
    out["sma_fast"] = out["close"].rolling(fast).mean()
    out["sma_slow"] = out["close"].rolling(slow).mean()
    out["vol_20"] = out["close"].pct_change().rolling(20).std() * np.sqrt(252)
    out["ready"] = out[["sma_fast", "sma_slow", "vol_20"]].notna().all(axis=1)
    return out


# --- Try it ---
from research_kit import load_prices

features = add_indicators(load_prices("data/aapl.csv"), 20, 50)
print(features[["close", "sma_fast", "sma_slow", "vol_20", "ready"]].iloc[48:51].round(3))

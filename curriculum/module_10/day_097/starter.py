import numpy as np


def performance(returns, periods=252):
    """Return annualised performance metrics for a return series."""
    return ...


# --- Try it ---
from research_kit import load_prices

returns = load_prices("data/aapl.csv")["close"].pct_change().dropna()
print(performance(returns))

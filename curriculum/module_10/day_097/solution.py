import numpy as np


def performance(returns, periods=252):
    """Return annualised performance metrics for a return series."""
    equity = (1 + returns).cumprod()
    volatility = returns.std() * np.sqrt(periods)
    sharpe = 0.0
    if volatility > 0:
        sharpe = returns.mean() * periods / volatility
    return {
        "total_return": equity.iloc[-1] - 1,
        "cagr": equity.iloc[-1] ** (periods / len(returns)) - 1,
        "volatility": volatility,
        "sharpe": sharpe,
        "max_drawdown": (equity / equity.cummax().clip(lower=1) - 1).min(),
    }


# --- Try it ---
from research_kit import load_prices

returns = load_prices("data/aapl.csv")["close"].pct_change().dropna()
for name, value in performance(returns).items():
    print(f"{name:14}{value:8.3f}")

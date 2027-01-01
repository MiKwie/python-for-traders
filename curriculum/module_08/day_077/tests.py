def check(t):
    import numpy as np
    import pandas as pd
    r = pd.Series([0.01, -0.005, 0.02, 0.0])
    t.call("sharpe_ratio", [r], r.mean() / r.std() * np.sqrt(252), "Mean divided by standard deviation, times the square root of periods.")
    e = r - 0.05 / 365
    t.call("sharpe_ratio", [r], e.mean() / e.std() * np.sqrt(365), "Subtract the risk-free rate per period.", risk_free=0.05, periods=365)
    t.call("sharpe_ratio", [pd.Series([0.0, 0.0, 0.0])], 0.0, "Handle a standard deviation of 0.")

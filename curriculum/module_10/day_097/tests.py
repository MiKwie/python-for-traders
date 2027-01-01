def check(t):
    import numpy as np
    import pandas as pd
    r = pd.Series([0.10, -0.20, 0.05, 0.02])
    e = (1 + r).cumprod()
    for periods in (252, 4):
        want = {"total_return": e.iloc[-1] - 1, "cagr": e.iloc[-1] ** (periods / 4) - 1, "volatility": r.std() * np.sqrt(periods),
                "sharpe": r.mean() / r.std() * np.sqrt(periods), "max_drawdown": -0.2}
        t.call("performance", [r], want, "Check each formula and use the periods parameter.", periods=periods)
    first = t.get("performance")(pd.Series([-0.10, 0.05]))
    t.true(abs(first["max_drawdown"] + 0.10) < 1e-9, "A loss on the first day counts as a drawdown. Use a starting peak of 1.", "First-day losses count")
    t.call("performance", [pd.Series([0.0, 0.0])], {"total_return": 0, "cagr": 0, "volatility": 0, "sharpe": 0.0, "max_drawdown": 0}, "Handle zero volatility.")

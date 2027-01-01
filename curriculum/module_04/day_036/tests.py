def check(t):
    import numpy as np
    import pandas as pd
    r = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"].pct_change()
    def want(target, w, m):
        return (target / (r.rolling(w).std() * np.sqrt(252))).clip(upper=m)
    t.call("vol_target_weight", [r, 0.15], want(0.15, 20, 1.5), "Divide the target by annualised rolling volatility and apply the cap.")
    t.call("vol_target_weight", [r, 0.30], want(0.30, 10, 1.0), "Use the window and max_weight parameters.", window=10, max_weight=1.0)

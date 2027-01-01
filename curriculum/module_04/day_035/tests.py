def check(t):
    import pandas as pd
    r = pd.read_csv("data/aapl.csv")["close"].pct_change().dropna()
    for level in (0.05, 0.01):
        q = r.quantile(level)
        t.call("tail_risk", [r], (q, r[r <= q].mean()), "Return the quantile first, then the mean of the tail.", level=level)

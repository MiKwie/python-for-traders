def check(t):
    import pandas as pd
    p = pd.DataFrame({"A": [100.0, 102.0, 101.0, 104.0], "B": [50.0, 51.0, 50.4, 52.1], "C": [20.0, 19.5, 19.9, 19.2]})
    t.call("least_correlated", [p, "A"], "C", "Find the lowest correlation of returns.")
    # Price levels and returns disagree here, so using prices fails.
    q = pd.DataFrame({"A": [100.0, 110.0, 105.0, 118.0, 112.0], "UP": [10.0, 10.5, 11.6, 12.0, 13.4], "FLAT": [30.0, 32.5, 30.0, 32.4, 30.0]})
    best = q.pct_change().dropna().corr()["A"].drop("A").idxmin()
    t.call("least_correlated", [q, "A"], best, "Correlate returns, not prices.")

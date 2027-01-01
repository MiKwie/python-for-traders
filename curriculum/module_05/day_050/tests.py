def check(t):
    import numpy as np
    import pandas as pd
    def want(c, f, s):
        a, b = c.rolling(f).mean(), c.rolling(s).mean()
        return np.select([(c > a) & (a > b), (c < a) & (a < b)], ["UP", "DOWN"], default="MIXED").tolist()
    c = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")["close"]
    f = t.get("classify")
    for fast, slow in [(20, 50), (5, 15)]:
        got = f(c, fast=fast, slow=slow)
        t.true(got is not None and got is not ..., "`classify` gives back nothing. Did you forget `return`?", "Labels returned")
        t.true(list(got) == want(c, fast, slow), f"Some labels are wrong for fast={fast}, slow={slow}. Check both conditions for UP and DOWN.", f"All labels correct for fast={fast}, slow={slow}")

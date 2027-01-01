def check(t):
    import numpy as np
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    for w in (60, 20):
        t.call("momentum_signal", [df], np.sign(df["close"].pct_change(w)).fillna(0).astype(int), "Use 1, -1 and 0, with 0 in the warm-up.", window=w)

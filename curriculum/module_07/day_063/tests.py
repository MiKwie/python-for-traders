def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    c = df["close"]
    for f, s in [(20, 50), (5, 30)]:
        t.call("crossover_signal", [df], (c.rolling(f).mean() > c.rolling(s).mean()).astype(int), "1 while the fast average is above the slow one, otherwise 0.", fast=f, slow=s)
    t.call("count_entries", [pd.Series([0, 1, 1, 0, 1])], 2, "Count changes from 0 to 1, not days in the market.")
    t.call("count_entries", [pd.Series([1, 1, 0])], 1, "A start at 1 counts as an entry.")

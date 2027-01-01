def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    for fast, slow in [(20, 50), (5, 10)]:
        given = df.copy()
        want = df.copy()
        want["sma_fast"] = want["close"].rolling(fast).mean()
        want["sma_slow"] = want["close"].rolling(slow).mean()
        want["trend"] = want["sma_fast"] / want["sma_slow"] - 1
        t.call("add_features", [given], want, "Check the column names, their order, and the parameters.", fast=fast, slow=slow)
        t.true(list(given.columns) == list(df.columns), "Your function changed the original table. Work on `df.copy()`.", "The original table is unchanged")

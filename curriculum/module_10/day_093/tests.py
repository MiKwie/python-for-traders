def check(t):
    import numpy as np
    from research_kit import load_prices
    df = load_prices("data/aapl.csv")
    for fast, slow in [(20, 50), (5, 10)]:
        given = df.copy()
        want = df.copy()
        want["sma_fast"] = df["close"].rolling(fast).mean()
        want["sma_slow"] = df["close"].rolling(slow).mean()
        want["vol_20"] = df["close"].pct_change().rolling(20).std() * np.sqrt(252)
        want["ready"] = want[["sma_fast", "sma_slow", "vol_20"]].notna().all(axis=1)
        t.call("add_indicators", [given, fast, slow], want, "Check the column names, their order, and the annualisation.")
        t.true(list(given.columns) == list(df.columns), "Your function changed its input. Work on a copy.", "The input is unchanged")

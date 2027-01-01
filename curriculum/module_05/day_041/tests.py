def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    for w in (20, 5):
        hi, lo = df["high"].rolling(w).max(), df["low"].rolling(w).min()
        t.call("range_position", [df, w], (df["close"] - lo) / (hi - lo), "Use highs for the top and lows for the bottom.")

def check(t):
    import pandas as pd
    c = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
    for start, windows in [("2025-01-01", [20, 50]), ("2024-06-03", [10])]:
        want = pd.DataFrame({"close": c})
        for n in windows:
            want[f"sma_{n}"] = c.rolling(n).mean()
        t.call("overlay_data", [c, start, windows], want.loc[start:], "Calculate the averages on the full history, then cut.")

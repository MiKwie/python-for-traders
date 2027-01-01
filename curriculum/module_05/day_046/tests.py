def check(t):
    import pandas as pd
    c = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
    def want(w, k):
        m, s = c.rolling(w).mean(), c.rolling(w).std(ddof=0)
        u, l = m + k * s, m - k * s
        return pd.DataFrame({"middle": m, "upper": u, "lower": l, "percent_b": (c - l) / (u - l)})
    t.call("bollinger", [c], want(20, 2), "Check the column names, their order, and `ddof=0`.")
    t.call("bollinger", [c], want(10, 1.5), "Use the window and k parameters.", window=10, k=1.5)

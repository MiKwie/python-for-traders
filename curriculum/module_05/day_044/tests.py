def check(t):
    import pandas as pd
    c = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
    def want(p):
        d = c.diff()
        g = d.clip(lower=0).ewm(alpha=1 / p, adjust=False, min_periods=p).mean()
        l = -d.clip(upper=0).ewm(alpha=1 / p, adjust=False, min_periods=p).mean()
        return 100 - 100 / (1 + g / l)
    t.call("rsi", [c], want(14), "Use Wilder's smoothing: alpha=1/period, adjust=False, min_periods=period.")
    t.call("rsi", [c], want(7), "Use the period parameter everywhere.", period=7)
    t.var("next_5", (c.shift(-5) / c - 1)[want(14) < 30].mean(), "Average `forward` on days when RSI is below 30.")

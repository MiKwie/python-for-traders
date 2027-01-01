def check(t):
    import pandas as pd
    c = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
    for f, s in [(10, 100), (5, 50)]:
        t.call("dip_in_uptrend", [c], (c > c.rolling(s).mean()) & (c < c.rolling(f).mean()), "Above the slow average and below the fast one.", fast=f, slow=s)

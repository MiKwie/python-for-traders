def check(t):
    import pandas as pd
    a = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
    b = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]
    both = pd.concat([a, b], axis=1, keys=["AAPL", "BTC"], sort=True)
    t.var("missing_aapl", int(both["AAPL"].isna().sum()), "Count only the AAPL column.")
    t.var("aligned", both.dropna(), "Remove every row that has a gap.")
    t.var("carried", both.ffill(), "Fill forward only. Filling backward uses future prices.")

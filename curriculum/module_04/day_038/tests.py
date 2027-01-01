def check(t):
    import pandas as pd
    t.call("max_drawdown", [pd.Series([100, 120, 90, 130, 125], index=list("abcde"))], (-0.25, "b"), "Look for the peak before the trough.")
    t.call("max_drawdown", [pd.Series([200.0, 100.0, 150.0], index=[1, 2, 3])], (-0.5, 1))
    c = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]
    dd = c / c.cummax() - 1
    t.call("max_drawdown", [c], (dd.min(), c.loc[:dd.idxmin()].idxmax()))

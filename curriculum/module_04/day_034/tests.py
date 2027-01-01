def check(t):
    import pandas as pd
    t.call("cagr", [pd.Series([100.0, 110.0, 121.0])], 0.21, "Two periods in a two-period year should give the total return.", periods=2)
    t.call("cagr", [pd.Series([100.0, 105.0, 121.0])], 0.10, "Growth of 1.21 over two years is 10% per year.", periods=1)
    c = pd.read_csv("data/aapl.csv")["close"]
    t.call("cagr", [c], (c.iloc[-1] / c.iloc[0]) ** (252 / (len(c) - 1)) - 1)

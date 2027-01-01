def check(t):
    import pandas as pd
    t.call("sma_distance", [pd.Series([10.0, 20.0, 30.0]), 2], pd.Series([float("nan"), 20 / 15 - 1, 30 / 25 - 1]), "Divide by the SMA and subtract 1. Leave the warm-up empty.")
    c = pd.read_csv("data/aapl.csv")["close"]
    t.call("sma_distance", [c, 50], c / c.rolling(50).mean() - 1)

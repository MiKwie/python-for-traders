def check(t):
    import pandas as pd
    p = pd.DataFrame({"AAPL": [100.0, 110.0, 110.0], "GOLD": [50.0, 50.0, 55.0]})
    t.call("portfolio_return", [p, {"AAPL": 0.6, "GOLD": 0.4}], pd.Series([0.06, 0.04], index=[1, 2]), "Weight each asset's return, add them up, and drop the first row.")
    t.call("portfolio_return", [p, {"AAPL": 1.0}], pd.Series([0.10, 0.0], index=[1, 2]), "Loop over the weights rather than using fixed names.")

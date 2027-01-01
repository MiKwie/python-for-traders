def check(t):
    import pandas as pd
    r = pd.Series([0.0, 0.01, 0.02, -0.01])
    t.call("net_returns", [pd.Series([0, 1, 1, -1]), r, 10], pd.Series([0.0, 0.009, 0.02, 0.008]), "A reversal costs twice. Holding costs nothing.")
    t.call("net_returns", [pd.Series([1, 1]), pd.Series([0.0, 0.01]), 50], pd.Series([-0.005, 0.01]), "Charge the opening position in the first row.")
    t.call("net_returns", [pd.Series([0, 0.5]), pd.Series([0.0, 0.0]), 20], pd.Series([0.0, -0.001]), "Half a position costs half as much.")

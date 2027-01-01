def check(t):
    import pandas as pd
    want = pd.DataFrame({"gross": [1, 1.1, 1.1, 1.1], "net": [1, 1.09, 1.09 * .99, 1.09 * .99], "hold": [1, 1.1, 1.21, 1.21]})
    t.call("equity_table", [pd.Series([100.0, 110.0, 121.0, 121.0]), pd.Series([1, 0, 0, 0]), 100], want, "Delay the position, charge costs on changes, then compound.")
    t.call("equity_table", [pd.Series([10.0, 20.0]), pd.Series([0, 0]), 10], pd.DataFrame({"gross": [1.0, 1], "net": [1.0, 1], "hold": [1.0, 2]}), "Without a position there are no costs.")

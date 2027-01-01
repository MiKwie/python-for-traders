def check(t):
    import pandas as pd
    s = pd.DataFrame({"high": [102.0, 110.0, 107.0], "low": [99.0, 106.0, 96.0], "close": [100.0, 108.0, 97.0]})
    t.call("true_range", [s], pd.Series([3.0, 10.0, 12.0]), "Compare high and low with the previous close too.")
    g = pd.DataFrame({"high": [50.0, 45.0], "low": [49.0, 44.0], "close": [50.0, 44.5]})
    t.call("true_range", [g], pd.Series([1.0, 6.0]), "Gaps down count as well. Use absolute values.")

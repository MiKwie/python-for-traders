def check(t):
    import pandas as pd
    t.call("equity_curve", [pd.Series([None, 0.10, -0.10], dtype=float)], pd.Series([10_000, 11_000, 9_900.0]), "Fill missing returns with 0, then compound.")
    t.call("equity_curve", [pd.Series([0.5, 0.5])], pd.Series([150.0, 225.0]), "Use the capital parameter and multiply returns, not add.", capital=100)

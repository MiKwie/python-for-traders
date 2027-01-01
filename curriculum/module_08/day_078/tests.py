def check(t):
    import pandas as pd
    t.call("size_for_drawdown", [pd.Series([0.10, -0.20, 0.05]), 0.10], 0.5, "Divide the limit by the size of the maximum drawdown.")
    t.call("size_for_drawdown", [pd.Series([-0.40, 0.10]), 0.10], 0.25, "A loss on the first day counts as well. Use a starting peak of 1.")
    t.call("size_for_drawdown", [pd.Series([0.01, -0.02]), 0.10], 1.0, "Never go above 1.0.")
    t.call("size_for_drawdown", [pd.Series([0.01, 0.02]), 0.10], 1.0, "Handle the case without a drawdown.")

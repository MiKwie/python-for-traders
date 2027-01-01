def check(t):
    import pandas as pd
    t.call("longest_drawdown", [pd.Series([10, 9, 8, 11, 10, 12])], 2, "Count the rows below the last peak.")
    t.call("longest_drawdown", [pd.Series([1, 2, 3])], 0, "A series that only rises has no drawdown.")
    t.call("longest_drawdown", [pd.Series([5, 4, 3, 4, 4, 6, 5])], 4)

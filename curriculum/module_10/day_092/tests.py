def check(t):
    import pandas as pd
    def frame(*closes):
        return pd.DataFrame({"close": closes}, index=pd.date_range("2025-01-01", periods=len(closes)), dtype=float)
    t.call("validate_prices", [frame(100, 101, 102)], [], "Clean data should return an empty list.", min_rows=3)
    t.call("validate_prices", [frame(100, 101)], ["ERROR: only 2 rows"], "Compare the number of rows with min_rows.", min_rows=3)
    t.call("validate_prices", [frame(100, 130, 100)], ["WARNING: 2 moves above 10%"], "Count the large moves and show max_move as a percentage.", min_rows=1, max_move=0.10)
    t.call("validate_prices", [frame(100, None, 100)], ["ERROR: missing closes"], min_rows=1)
    t.call("validate_prices", [frame(100, 95, 0)], ["ERROR: non-positive closes", "WARNING: 1 moves above 15%"], "Keep the order given in the task.", min_rows=1)

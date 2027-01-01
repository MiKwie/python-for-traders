def check(t):
    import pandas as pd
    d = pd.date_range("2025-01-01", periods=4)
    r = pd.DataFrame({"A": [0.02, 0.01, -0.01, -0.02], "B": [0.0, 0.01, 0.01, 0.01]}, index=d)
    t.call("choose_and_test", [r, "2025-01-02"], ("A", -0.015), "Choose on the training period only, then measure on the rest.")
    t.call("choose_and_test", [r, "2025-01-03"], ("A", -0.02) if r["A"][:3].mean() > r["B"][:3].mean() else ("B", 0.01), "The split date itself belongs to the training period.")

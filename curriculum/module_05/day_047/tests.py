def check(t):
    import pandas as pd
    p = pd.DataFrame({"A": [100.0, 101.0, 102.0, 110.0], "B": [50.0, 52.0, 53.0, 53.0]})
    t.call("leader", [p, 2], pd.Series(["B", "A"], index=[2, 3]), "Drop the warm-up rows, then find the column with the highest momentum.")
    t.call("leader", [p, 1], pd.Series(["B", "B", "A"], index=[1, 2, 3]), "Use the window parameter.")

def check(t):
    import pandas as pd
    a, b, c = pd.Series([1, 1, 0, 0]), pd.Series([1, 0, 1, 0]), pd.Series([1, 0, 0, 0])
    t.call("combine", [[a, b, c], 2], pd.Series([1, 0, 0, 0]), "Count how many strategies are long in each row.")
    t.call("combine", [[a, b, c], 1], pd.Series([1, 1, 1, 0]), "Use the minimum parameter.")
    t.call("combine", [[a, b], 2], pd.Series([1, 0, 0, 0]), "It should work with any number of signals.")

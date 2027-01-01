def check(t):
    import pandas as pd
    def s(*v):
        return pd.Series([bool(x) for x in v])
    t.call("hold_between", [s(0, 1, 0, 0, 0, 1), s(0, 0, 0, 1, 0, 0)], pd.Series([0, 1, 1, 0, 0, 1]), "Hold from the entry until the exit.")
    t.call("hold_between", [s(1, 0, 1), s(0, 0, 1)], pd.Series([1, 1, 0]), "When both happen on one day, the exit wins. Set exits last.")
    t.call("hold_between", [s(0, 0), s(1, 0)], pd.Series([0, 0]), "An exit without a position leaves you flat.")

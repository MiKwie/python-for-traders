def check(t):
    import pandas as pd
    t.call("crossed_below", [pd.Series([35, 29, 28, 31, 25]), 30], pd.Series([False, True, False, False, True]), "Signal only on the day of the cross.")
    t.call("crossed_below", [pd.Series([20, 30, 29]), 30], pd.Series([False, False, True]), "Exactly at the level counts as 'at or above'. The first row is False.")

import pandas as pd


def hold_between(entry, exit_):
    return ...


entry = pd.Series([False, True, False, False, False, True])
exit_ = pd.Series([False, False, False, True, False, False])
print(hold_between(entry, exit_).tolist())

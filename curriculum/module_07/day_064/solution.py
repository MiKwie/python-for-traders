import pandas as pd


def hold_between(entry, exit_):
    signal = pd.Series(float("nan"), index=entry.index)
    signal[entry] = 1
    signal[exit_] = 0
    return signal.ffill().fillna(0).astype(int)


entry = pd.Series([False, True, False, False, False, True])
exit_ = pd.Series([False, False, False, True, False, False])
print(hold_between(entry, exit_).tolist())

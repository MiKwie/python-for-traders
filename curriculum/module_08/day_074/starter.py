import pandas as pd


def net_returns(position, returns, bps):
    return ...


position = pd.Series([0, 1, 1, -1])
returns = pd.Series([0.0, 0.01, 0.02, -0.01])
print(net_returns(position, returns, 10))

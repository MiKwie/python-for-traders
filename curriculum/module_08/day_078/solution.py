import pandas as pd


def size_for_drawdown(returns, limit):
    equity = (1 + returns).cumprod()
    peak = equity.cummax().clip(lower=1)
    max_dd = (equity / peak - 1).min()
    if max_dd == 0:
        return 1.0
    return min(1.0, limit / abs(max_dd))


print(size_for_drawdown(pd.Series([0.10, -0.20, 0.05]), 0.10))

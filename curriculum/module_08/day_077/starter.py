import numpy as np
import pandas as pd


def sharpe_ratio(returns, risk_free=0.0, periods=252):
    return ...


print(sharpe_ratio(pd.Series([0.01, -0.005, 0.02, 0.0])))

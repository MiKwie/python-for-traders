import numpy as np
import pandas as pd


def sharpe_ratio(returns, risk_free=0.0, periods=252):
    excess = returns - risk_free / periods
    deviation = excess.std()
    if deviation == 0:
        return 0.0
    return excess.mean() / deviation * np.sqrt(periods)


print(sharpe_ratio(pd.Series([0.01, -0.005, 0.02, 0.0])))

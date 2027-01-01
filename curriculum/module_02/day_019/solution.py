import math
from statistics import stdev


def annualised_vol(returns, periods=252):
    if len(returns) < 2:
        return 0.0
    return stdev(returns) * math.sqrt(periods)


print(annualised_vol([0.01, -0.01, 0.02, 0.0]))

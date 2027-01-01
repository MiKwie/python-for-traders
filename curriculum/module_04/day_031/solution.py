import numpy as np


def capped_returns(prices, limit):
    prices = np.array(prices)
    returns = prices[1:] / prices[:-1] - 1
    return np.clip(returns, -limit, limit)


print(capped_returns([100, 120, 90, 91], 0.10))

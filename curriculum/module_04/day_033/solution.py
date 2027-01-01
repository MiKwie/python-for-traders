import pandas as pd


def portfolio_return(prices, weights):
    returns = prices.pct_change().dropna()
    total = 0
    for name, weight in weights.items():
        total = total + returns[name] * weight
    return total


prices = pd.DataFrame({"AAPL": [100.0, 110.0, 110.0], "GOLD": [50.0, 50.0, 55.0]})
print(portfolio_return(prices, {"AAPL": 0.6, "GOLD": 0.4}))

import pandas as pd


def portfolio_return(prices, weights):
    return ...


prices = pd.DataFrame({"AAPL": [100.0, 110.0, 110.0], "GOLD": [50.0, 50.0, 55.0]})
print(portfolio_return(prices, {"AAPL": 0.6, "GOLD": 0.4}))

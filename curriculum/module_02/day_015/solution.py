def total_return(prices):
    if len(prices) < 2:
        return 0.0
    return prices[-1] / prices[0] - 1


# AAPL closes, 10-14 March 2025
closes = [227.48, 220.84, 216.98, 209.68, 213.49]
print(total_return(closes))

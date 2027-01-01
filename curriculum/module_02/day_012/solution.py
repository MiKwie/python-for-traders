def price_bounds(prices):
    return min(prices), max(prices)


closes = [227.48, 220.84, 216.98, 209.68, 213.49]
low, high = price_bounds(closes)

print(price_bounds(closes))

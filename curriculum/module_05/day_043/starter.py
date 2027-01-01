def ema_list(prices, span):
    alpha = 2 / (span + 1)
    result = [prices[0]]
    # Loop over the remaining prices
    return result


print(ema_list([10, 11, 12], 3))

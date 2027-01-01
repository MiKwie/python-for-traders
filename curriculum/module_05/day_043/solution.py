def ema_list(prices, span):
    alpha = 2 / (span + 1)
    result = [prices[0]]
    for price in prices[1:]:
        result.append(alpha * price + (1 - alpha) * result[-1])
    return result


print(ema_list([10, 11, 12], 3))

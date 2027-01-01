def moving_average(prices, window):
    """Average of each full window of prices."""
    result = []
    for end in range(window, len(prices) + 1):
        section = prices[end - window:end]
        result.append(round(sum(section) / window, 2))
    return result


# AAPL closes, 3-10 March 2025
closes = [238.03, 235.93, 235.74, 235.33, 239.07, 227.48]
print(moving_average(closes, 3))
print(f"{len(closes)} prices, {len(moving_average(closes, 3))} averages")

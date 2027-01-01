def drawdown(prices):
    peak = prices[0]
    worst = 0.0
    for price in prices:
        peak = max(peak, price)
        worst = min(worst, price / peak - 1)
    return worst


def run_tests(function):
    # Add your assert lines here
    pass


run_tests(drawdown)
print("All tests passed")

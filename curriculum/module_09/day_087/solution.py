def drawdown(prices):
    peak = prices[0]
    worst = 0.0
    for price in prices:
        peak = max(peak, price)
        worst = min(worst, price / peak - 1)
    return worst


def run_tests(function):
    assert abs(function([100, 120, 90]) - (-0.25)) < 1e-9
    assert function([100, 110, 120]) == 0
    assert function([100]) == 0


run_tests(drawdown)
print("All tests passed")

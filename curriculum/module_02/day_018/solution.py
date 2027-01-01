def simple_returns(prices):
    """Return the change between each pair of neighbouring prices."""
    returns = []
    for i in range(1, len(prices)):
        returns.append(prices[i] / prices[i - 1] - 1)
    return returns


print(simple_returns([100, 110, 99]))

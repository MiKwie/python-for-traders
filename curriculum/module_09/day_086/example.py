def position_value(size: int, price: float) -> float:
    """Market value of a position in quote currency."""
    return size * price


def find_price(prices: dict[str, float], symbol: str) -> float | None:
    """Latest price, or None when the symbol is unknown."""
    return prices.get(symbol)


prices = {"AAPL": 271.86, "GOLD": 4341.10}

print(position_value(100, prices["AAPL"]))
print(find_price(prices, "TSLA"))
print(find_price.__annotations__)

# Hints are not enforced when the code runs:
print(position_value("ab", 2))

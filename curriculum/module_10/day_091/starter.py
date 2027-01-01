import pandas as pd


def load_prices(path):
    """Load a price file with a sorted, unique date index."""
    return ...


# --- Try it ---
prices = load_prices("data/aapl.csv")
print(prices.tail(3))

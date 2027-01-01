import pandas as pd


def validate_prices(df, min_rows=250, max_move=0.15):
    """Return a list of data problems. An empty list means none were found."""
    problems = []
    # Add the four checks
    return problems


# --- Try it ---
from research_kit import load_prices

print(validate_prices(load_prices("data/aapl.csv")))
print(validate_prices(load_prices("data/gold.csv")))

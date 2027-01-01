import pandas as pd


def load_prices(path):
    """Load a price file with a sorted, unique date index."""
    df = pd.read_csv(path, parse_dates=["date"], index_col="date")
    if "close" not in df.columns:
        raise ValueError(f"{path} has no close column")
    df = df.sort_index()
    return df[~df.index.duplicated()]


# --- Try it ---
prices = load_prices("data/aapl.csv")
print(prices.tail(3))

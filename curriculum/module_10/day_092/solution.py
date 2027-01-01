import pandas as pd


def validate_prices(df, min_rows=250, max_move=0.15):
    """Return a list of data problems. An empty list means none were found."""
    problems = []
    close = df["close"]
    if len(df) < min_rows:
        problems.append(f"ERROR: only {len(df)} rows")
    if close.isna().any():
        problems.append("ERROR: missing closes")
    if (close <= 0).any():
        problems.append("ERROR: non-positive closes")
    large = (close.pct_change().abs() > max_move).sum()
    if large > 0:
        problems.append(f"WARNING: {large} moves above {max_move:.0%}")
    return problems


# --- Try it ---
from research_kit import load_prices

print(validate_prices(load_prices("data/aapl.csv")))
print(validate_prices(load_prices("data/gold.csv")))

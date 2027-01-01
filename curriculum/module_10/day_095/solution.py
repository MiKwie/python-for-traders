def generate_signals(features, config):
    """Add a 1/0 signal column, known at each close."""
    out = features.copy()
    is_long = out["ready"] & (out["sma_fast"] > out["sma_slow"])
    out["signal"] = is_long.astype(int)
    return out


# --- Try it ---
from research_kit import StrategyConfig, add_indicators, load_prices

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
signals = generate_signals(features, config)
print(signals["signal"].value_counts())
print(f"Entries: {(signals['signal'].diff() == 1).sum()}")

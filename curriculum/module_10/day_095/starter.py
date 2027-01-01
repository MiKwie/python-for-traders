def generate_signals(features, config):
    """Add a 1/0 signal column, known at each close."""
    return ...


# --- Try it ---
from research_kit import StrategyConfig, add_indicators, load_prices

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
signals = generate_signals(features, config)
print(signals)

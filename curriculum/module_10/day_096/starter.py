def run_backtest(signals, config):
    """Simulate the signal column with a one-day delay and costs."""
    return ...


# --- Try it ---
from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
result = run_backtest(generate_signals(features, config), config)
print(result)

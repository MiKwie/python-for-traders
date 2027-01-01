from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices, run_backtest

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
result = run_backtest(generate_signals(features, config), config)
active = result[result["ready"]]

print(f"Evaluation starts {active.index[0]:%Y-%m-%d}, {len(active)} days")
print(f"Time in market: {active['position'].mean():.0%}")
print(f"Position changes: {active['position'].diff().abs().sum():.0f}")
print(f"Total costs: {active['cost'].sum():.2%}")

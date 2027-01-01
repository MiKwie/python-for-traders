from research_kit import StrategyConfig, add_indicators, load_prices

config = StrategyConfig("Trend")
df = load_prices("data/aapl.csv")

full = add_indicators(df, config.fast, config.slow)
short = add_indicators(df.iloc[:400], config.fast, config.slow)

state_full = (full["sma_fast"] > full["sma_slow"]).iloc[:400]
state_short = short["sma_fast"] > short["sma_slow"]
print(f"Past unchanged when the future is removed: {state_full.equals(state_short)}")

from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices
from research_kit import performance, plot_backtest, run_backtest, validate_prices

config = StrategyConfig("Trend")
for name in ["aapl", "sp500", "gold"]:
    df = load_prices(f"data/{name}.csv")
    problems = validate_prices(df)
    features = add_indicators(df, config.fast, config.slow)
    result = run_backtest(generate_signals(features, config), config)
    test = result.loc["2025-01-01":]

    strategy = performance(test["net"])
    hold = performance(test["returns"])
    print(f"{name:6} out-of-sample Sharpe: strategy {strategy['sharpe']:.2f}, hold {hold['sharpe']:.2f}")
    print(f"       max drawdown: strategy {strategy['max_drawdown']:.1%}, hold {hold['max_drawdown']:.1%}")

fig = plot_backtest(result, "Gold trend strategy")
fig.add_vline(x="2025-01-01", line_dash="dash")

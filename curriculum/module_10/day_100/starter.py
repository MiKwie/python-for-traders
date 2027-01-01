from research_kit import StrategyConfig, add_indicators, build_report, generate_signals, load_prices
from research_kit import performance, plot_backtest, run_backtest, validate_prices


def run_research(path, config, split):
    """Run the complete research workflow for one market."""
    df = load_prices(path)
    # 1. Validate, and stop at errors
    # 2. Indicators, signals, backtest
    # 3. Keep the ready rows and split them by date
    # 4. Metrics, report, chart
    return ...


config = StrategyConfig("Trend")
result = run_research("data/aapl.csv", config, "2025-01-01")
print(result)

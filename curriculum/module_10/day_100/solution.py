from research_kit import StrategyConfig, add_indicators, build_report, generate_signals, load_prices
from research_kit import performance, plot_backtest, run_backtest, validate_prices


def run_research(path, config, split):
    """Run the complete research workflow for one market."""
    df = load_prices(path)
    problems = validate_prices(df)
    for problem in problems:
        if problem.startswith("ERROR"):
            raise ValueError(problem)

    features = add_indicators(df, config.fast, config.slow)
    result = run_backtest(generate_signals(features, config), config)

    active = result[result["ready"]]
    before = active[active.index < split]
    after = active[active.index >= split]
    results = {
        "In-sample strategy": performance(before["net"]),
        "In-sample hold": performance(before["returns"]),
        "Out-of-sample strategy": performance(after["net"]),
        "Out-of-sample hold": performance(after["returns"]),
    }
    report = build_report(config.describe(), results, problems)
    return report, plot_backtest(active, config.describe())


config = StrategyConfig("Trend")
report, fig = run_research("data/aapl.csv", config, "2025-01-01")
print(report)

with open("research_report.md", "w") as file:
    file.write(report)

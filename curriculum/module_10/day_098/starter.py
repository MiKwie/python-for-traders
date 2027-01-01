import plotly.graph_objects as go
from plotly.subplots import make_subplots


def plot_backtest(result, title):
    """Draw equity against the benchmark, with drawdown below."""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, row_heights=[0.7, 0.3])
    # Add three traces and the title
    return fig


# --- Try it ---
from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices, run_backtest

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
fig = plot_backtest(run_backtest(generate_signals(features, config), config), "AAPL trend strategy")

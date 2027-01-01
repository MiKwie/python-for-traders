import plotly.graph_objects as go
from plotly.subplots import make_subplots


def plot_backtest(result, title):
    """Draw equity against the benchmark, with drawdown below."""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, row_heights=[0.7, 0.3])
    drawdown = result["equity"] / result["equity"].cummax() - 1
    fig.add_trace(go.Scatter(x=result.index, y=result["equity"], name="Strategy"), row=1, col=1)
    fig.add_trace(go.Scatter(x=result.index, y=result["hold"], name="Buy and hold", line_color="gray"), row=1, col=1)
    fig.add_trace(go.Scatter(x=result.index, y=drawdown, name="Drawdown", fill="tozeroy"), row=2, col=1)
    fig.update_layout(title=title, height=520)
    fig.update_yaxes(title_text="Growth of 1", row=1, col=1)
    fig.update_yaxes(tickformat=".0%", row=2, col=1)
    return fig


# --- Try it ---
from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices, run_backtest

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
fig = plot_backtest(run_backtest(generate_signals(features, config), config), "AAPL trend strategy")

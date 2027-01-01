import plotly.graph_objects as go
from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices, run_backtest

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
result = run_backtest(generate_signals(features, config), config)

fig = go.Figure()
fig.add_trace(go.Scatter(x=result.index, y=result["position"], fill="tozeroy", name="Position"))
fig.add_vline(x="2025-01-01", line_dash="dash")
fig.update_layout(title="When was the strategy invested?", height=300)

print("The dashed line marks the start of the out-of-sample period")

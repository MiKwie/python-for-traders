import pandas as pd
import plotly.graph_objects as go

close = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]

fig = go.Figure()
fig.add_trace(go.Scatter(x=close.index, y=close, name="BTCUSDT"))
fig.update_layout(title="Bitcoin daily close", yaxis_title="USDT", height=420)

print("Drag to zoom, double-click to reset")

import pandas as pd
import plotly.graph_objects as go

close = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]
sma = close.rolling(50).mean()

fig = go.Figure()
fig.add_trace(go.Scatter(x=close.index, y=close, name="Close"))
fig.add_trace(go.Scatter(x=sma.index, y=sma, name="SMA 50"))
fig.update_layout(yaxis_type="log")

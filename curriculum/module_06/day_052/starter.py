import pandas as pd
import plotly.graph_objects as go

close = pd.read_csv("data/btcusd.csv", parse_dates=["date"], index_col="date")["close"]
sma = close.rolling(50).mean()

fig = go.Figure()
# Add two traces, then update the layout

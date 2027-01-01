import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

close = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")["close"]
middle = close.rolling(20).mean()
width = close.rolling(20).std(ddof=0)
bandwidth = 4 * width / middle

table = pd.DataFrame({
    "close": close, "upper": middle + 2 * width,
    "lower": middle - 2 * width, "bandwidth": bandwidth,
}).loc["2025"]

fig = make_subplots(rows=2, cols=1, shared_xaxes=True, row_heights=[0.7, 0.3])
fig.add_trace(go.Scatter(x=table.index, y=table["upper"], name="Upper", line_width=1), row=1, col=1)
fig.add_trace(go.Scatter(x=table.index, y=table["lower"], name="Lower", line_width=1, fill="tonexty"), row=1, col=1)
fig.add_trace(go.Scatter(x=table.index, y=table["close"], name="Close"), row=1, col=1)
fig.add_trace(go.Scatter(x=table.index, y=table["bandwidth"], name="Bandwidth"), row=2, col=1)
fig.update_layout(title="AAPL 2025 with Bollinger Bands", height=520)

print(f"No warm-up gaps: {table.isna().sum().sum() == 0}")

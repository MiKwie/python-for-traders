import pandas as pd
import plotly.graph_objects as go

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
view = df.loc["2025-03":"2025-05"]

fig = go.Figure(go.Candlestick(
    x=view.index,
    open=view["open"], high=view["high"],
    low=view["low"], close=view["close"],
    name="AAPL",
))
fig.update_xaxes(rangebreaks=[dict(bounds=["sat", "mon"])])
fig.update_layout(title="AAPL, March to May 2025", xaxis_rangeslider_visible=False, height=450)

print(f"{len(view)} candles, {(view['close'] > view['open']).sum()} green")

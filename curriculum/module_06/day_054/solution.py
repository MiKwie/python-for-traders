import pandas as pd
import plotly.graph_objects as go


def candles(df, start, end):
    view = df.loc[start:end]
    fig = go.Figure(go.Candlestick(
        x=view.index,
        open=view["open"], high=view["high"],
        low=view["low"], close=view["close"],
    ))
    fig.update_layout(xaxis_rangeslider_visible=False)
    return fig


df = pd.read_csv("data/gold.csv", parse_dates=["date"], index_col="date")
fig = candles(df, "2025-10-01", "2025-10-31")

import pandas as pd
import plotly.graph_objects as go

series = []
names = ["aapl", "sp500", "gold", "btcusd", "eurusd"]
for name in names:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    series.append(df["close"])
returns = pd.concat(series, axis=1, keys=names, sort=True).dropna().pct_change().dropna()
corr = returns.corr()

fig = go.Figure(go.Heatmap(
    z=corr, x=corr.columns, y=corr.index,
    zmin=-1, zmax=1, colorscale="RdBu",
    text=corr.round(2), texttemplate="%{text}",
))
fig.update_layout(title="Correlation of daily returns, 2023-2025", height=450)

print(corr.round(2))

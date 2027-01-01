import pandas as pd
import plotly.graph_objects as go

close = pd.read_csv("data/sp500.csv", parse_dates=["date"], index_col="date")["close"]
returns = close.pct_change()

rows = []
for fast in [5, 10, 20, 30, 50]:
    for slow in [20, 50, 100, 150]:
        if fast >= slow:
            continue
        signal = (close.rolling(fast).mean() > close.rolling(slow).mean()).astype(int)
        total = (1 + signal.shift(1) * returns).prod() - 1
        rows.append({"fast": fast, "slow": slow, "result": round(total, 3)})

grid = pd.DataFrame(rows).pivot(index="fast", columns="slow", values="result")
print(grid)
print(f"Buy and hold: {close.iloc[-1] / close.iloc[0] - 1:.3f}")

fig = go.Figure(go.Heatmap(z=grid, x=grid.columns.astype(str), y=grid.index.astype(str), texttemplate="%{z}"))
fig.update_layout(title="Total return before costs", xaxis_title="Slow", yaxis_title="Fast", height=420)

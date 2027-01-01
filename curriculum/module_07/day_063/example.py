import pandas as pd
import plotly.graph_objects as go

df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
fast = df["close"].rolling(20).mean()
slow = df["close"].rolling(50).mean()
signal = (fast > slow).astype(int)
change = signal.diff().fillna(signal)

buys = df.index[change == 1]
sells = df.index[change == -1]
print(f"Entries: {len(buys)}, exits: {len(sells)}")

fig = go.Figure()
fig.add_trace(go.Scatter(x=df.index, y=df["close"], name="Close", line_color="gray"))
fig.add_trace(go.Scatter(x=df.index, y=fast, name="SMA 20"))
fig.add_trace(go.Scatter(x=df.index, y=slow, name="SMA 50"))
fig.add_trace(go.Scatter(x=buys, y=df.loc[buys, "close"], name="Buy signal", mode="markers",
                         marker=dict(symbol="triangle-up", size=12, color="green")))
fig.add_trace(go.Scatter(x=sells, y=df.loc[sells, "close"], name="Sell signal", mode="markers",
                         marker=dict(symbol="triangle-down", size=12, color="red")))
fig.update_layout(title="AAPL: 20/50 crossover signals", height=480)

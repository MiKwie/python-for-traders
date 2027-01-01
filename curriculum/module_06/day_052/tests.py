def check(t):
    import pandas as pd
    close = pd.read_csv("data/btcusd.csv")["close"]
    fig = t.get("fig")
    t.true(len(fig.data) == 2, f"The figure should have 2 traces. It has {len(fig.data)}.", "Two traces")
    traces = {trace.name: trace for trace in fig.data}
    t.true(set(traces) == {"Close", "SMA 50"}, "Name the traces `Close` and `SMA 50`.", "Trace names are correct")
    t.true(list(traces["Close"].y) == close.tolist(), "The `Close` trace should show the BTC closes.", "Close data is correct")
    t.true(abs(traces["SMA 50"].y[-1] - close.tail(50).mean()) < 0.01, "The `SMA 50` trace should show the 50-day average.", "SMA data is correct")
    t.true(fig.layout.yaxis.type == "log", "Set `yaxis_type=\"log\"` in update_layout.", "Log scale is on")

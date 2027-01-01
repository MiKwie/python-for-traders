def check(t):
    import pandas as pd
    table = pd.DataFrame({"equity": [1.0, 1.2, 0.9], "hold": [1.0, 1.1, 1.3]}, index=pd.date_range("2025-01-01", periods=3))
    fig = t.get("plot_backtest")(table, "TEST")
    traces = {trace.name: trace for trace in fig.data}
    t.true(set(traces) == {"Strategy", "Buy and hold", "Drawdown"}, f"The traces should be Strategy, Buy and hold and Drawdown. I found {sorted(str(n) for n in traces)}.", "Three named traces")
    t.true(list(traces["Strategy"].y) == [1.0, 1.2, 0.9], "Strategy should show the equity column.", "Strategy data is correct")
    t.true(list(traces["Buy and hold"].y) == [1.0, 1.1, 1.3], "Buy and hold should show the hold column.", "Benchmark data is correct")
    t.true(abs(traces["Drawdown"].y[-1] + 0.25) < 1e-9, "Drawdown should be equity divided by its running maximum, minus 1.", "Drawdown data is correct")
    t.true(traces["Drawdown"].yaxis == "y2", "Put the drawdown in row 2.", "Drawdown is in the lower panel")
    t.true(fig.layout.title.text == "TEST", "Use the title parameter.", "Title is correct")

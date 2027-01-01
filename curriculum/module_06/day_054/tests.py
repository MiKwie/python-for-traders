def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    fig = t.get("candles")(df, "2024-02-01", "2024-02-29")
    t.true(fig is not None and fig is not ..., "Return the figure from the function.", "Figure returned")
    view = df.loc["2024-02-01":"2024-02-29"]
    t.true(len(fig.data) > 0 and fig.data[0].type == "candlestick", "Add a `go.Candlestick` trace.", "Candlestick trace found")
    trace = fig.data[0]
    for column in ("open", "high", "low", "close"):
        t.true(list(trace[column]) == view[column].tolist(), f"The {column} values are not right. Use only the selected dates, and check the columns.", f"{column} values are correct")
    t.true(fig.layout.xaxis.rangeslider.visible is False, "Set `xaxis_rangeslider_visible=False`.", "Range slider is off")

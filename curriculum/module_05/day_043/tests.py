def check(t):
    import pandas as pd
    t.call("ema_list", [[10, 11, 12], 3], [10, 10.5, 11.25], "Blend the new price with the previous EMA.")
    data = pd.read_csv("data/aapl.csv")["close"].tolist()[:60]
    t.call("ema_list", [data, 20], pd.Series(data).ewm(span=20, adjust=False).mean().tolist(), "The result should match pandas.")

def check(t):
    import pandas as pd
    want = pd.DataFrame({"position": [0.0, 1, 0, 1], "returns": [0, .1, -.1, .1], "strategy": [0, .1, 0, .1]})
    t.call("backtest", [pd.Series([100.0, 110.0, 99.0, 108.9]), pd.Series([1, 0, 1, 1])], want, "Shift the signal by one row, and fill the gaps with 0.")
    short = pd.DataFrame({"position": [0.0, -1], "returns": [0, -.5], "strategy": [0, .5]})
    t.call("backtest", [pd.Series([10.0, 5.0]), pd.Series([-1, 0])], short, "A short position earns when price falls.")

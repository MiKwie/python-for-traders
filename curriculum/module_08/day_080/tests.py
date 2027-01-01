def check(t):
    import pandas as pd
    e = [1.0, 1.09, 1.09 * 0.9, 1.09 * 0.9 * 0.99]
    t.call("full_backtest", [pd.Series([100.0, 110.0, 99.0, 99.0]), pd.Series([1, 1, 0, 0])],
           {"total_return": e[-1] - 1, "max_drawdown": e[-1] / 1.09 - 1, "trades": 2, "costs": 0.02}, "Shift the signal and charge costs on each change.", bps=100)
    t.call("full_backtest", [pd.Series([10.0, 20.0]), pd.Series([0, 0])], {"total_return": 0, "max_drawdown": 0, "trades": 0, "costs": 0}, "A strategy that never trades earns and costs nothing.")

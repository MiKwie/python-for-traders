def check(t):
    import pandas as pd
    from research_kit import StrategyConfig
    config = StrategyConfig("T", cost_bps=100)
    s = pd.DataFrame({"close": [100.0, 110.0, 99.0, 99.0], "signal": [1, 1, 0, 0]})
    want = s.copy()
    want["position"] = [0.0, 1, 1, 0]
    want["returns"] = [0.0, 0.1, -0.1, 0]
    want["cost"] = [0.0, 0.01, 0, 0.01]
    want["net"] = [0.0, 0.09, -0.1, -0.01]
    want["equity"] = [1.0, 1.09, 0.981, 0.97119]
    want["hold"] = [1.0, 1.1, 0.99, 0.99]
    t.call("run_backtest", [s.copy(), config], want, "Delay by one row, charge costs on changes, and keep the column order.")
    free = StrategyConfig("T", cost_bps=0)
    got = t.get("run_backtest")(pd.DataFrame({"close": [10.0, 12.0, 9.0], "signal": [1, 1, 1]}), free)
    t.true(abs(got["equity"].iloc[-1] - got["hold"].iloc[-1]) < 1e-12, "Always long at zero cost must equal buy and hold.", "The buy-and-hold invariant holds")

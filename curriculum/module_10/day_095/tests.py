def check(t):
    import pandas as pd
    from research_kit import StrategyConfig
    f = pd.DataFrame({"close": [1.0, 2, 3, 4], "sma_fast": [2.0, 2, 1, 5], "sma_slow": [1.0, 1, 2, 5], "ready": [False, True, True, True]})
    want = f.copy()
    want["signal"] = [0, 1, 0, 0]
    given = f.copy()
    t.call("generate_signals", [given, StrategyConfig("T")], want, "Require ready AND fast above slow. Equal averages mean flat.")
    t.true("signal" not in given.columns, "Your function changed its input. Work on a copy.", "The input is unchanged")

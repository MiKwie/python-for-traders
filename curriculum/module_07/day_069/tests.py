def check(t):
    import pandas as pd
    df = pd.DataFrame({"close": [1.0, 2.0, 3.0, 4.0, 5.0, 9.0]})
    def trailing(d):
        return (d["close"] > d["close"].rolling(2).mean()).astype(int)
    def tomorrow(d):
        return (d["close"].shift(-1) > d["close"]).astype(int)
    def full_sample(d):
        return (d["close"] > d["close"].mean()).astype(int)
    t.call("has_lookahead", [trailing, df, 4], False, "Compare only the first `cut` signals.")
    t.call("has_lookahead", [tomorrow, df, 4], True)
    t.call("has_lookahead", [full_sample, df, 5], True, "A full-sample average is look-ahead too.")

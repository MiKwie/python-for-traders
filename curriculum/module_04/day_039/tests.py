def check(t):
    import pandas as pd
    def frame(h, l, c):
        return pd.DataFrame({"high": h, "low": l, "close": c})
    t.call("find_problems", [frame([101.0, 99.0], [99.0, 100.0], [100.0, 150.0])], ["high below low", "suspicious move"])
    t.call("find_problems", [frame([101.0, 102.0], [99.0, 98.0], [100.0, 101.0])], [], "Clean data should return an empty list.")
    t.call("find_problems", [frame([1.0, 1.0], [-1.0, -1.0], [0.9, 0.0])], ["non-positive close", "suspicious move"], "Zero is not a valid price.")
    t.call("find_problems", [frame([101.0, 112.0], [99.0, 98.0], [100.0, 110.0])], ["suspicious move"], "Use the max_move parameter.", max_move=0.05)

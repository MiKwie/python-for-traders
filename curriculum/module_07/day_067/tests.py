def check(t):
    import pandas as pd
    def b(*rows):
        return pd.DataFrame(rows, columns=["open", "high", "low", "close"], dtype=float)
    t.call("simulate_short", [b((100, 102, 98, 99), (99, 100, 89, 90)), 105, 90], (90, "target"))
    t.call("simulate_short", [b((100, 106, 98, 99)), 105, 90], (105, "stop"))
    t.call("simulate_short", [b((108, 110, 107, 109)), 105, 90], (108.0, "gap"), "A gap fills you at the open, not at your stop.")
    t.call("simulate_short", [b((100, 106, 89, 99)), 105, 90], (105, "stop"), "When both are touched, assume the stop came first.")
    t.call("simulate_short", [b((100, 101, 99, 100.5)), 105, 90], (100.5, "open"))

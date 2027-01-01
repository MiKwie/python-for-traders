def check(t):
    kind = t.get("StrategyConfig")
    c = kind("Trend")
    for name, value in [("fast", 20), ("slow", 50), ("cost_bps", 5.0)]:
        t.true(getattr(c, name, None) == value, f"`{name}` should have the default {value}.", f"`{name}` default is correct")
    t.true(hasattr(c, "describe"), "Add the method `describe(self)`.", "`describe` exists")
    t.true(c.describe() == "Trend: long when SMA(20) > SMA(50), 5.0 bp costs", f"`describe()` returned {c.describe()!r}. Compare it with the text in the task.", "Description is correct")
    t.true(kind("X", 5, 9, 2.5).describe() == "X: long when SMA(5) > SMA(9), 2.5 bp costs", "Build the description from the actual values.", "Description uses the values")
    t.raises("StrategyConfig", ["X", 50, 50], ValueError, "fast must be smaller than slow.")
    t.raises("StrategyConfig", ["X", 0, 10], ValueError, "fast must be at least 1.")
    t.raises("StrategyConfig", ["X", 5, 10, -1.0], ValueError, "Reject negative costs.")

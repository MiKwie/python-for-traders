def check(t):
    t.call("is_breakout", [[10, 12, 11, 13], 3], True)
    t.call("is_breakout", [[15, 12, 11, 13], 3], False, "Look at all 3 closes before the latest.")
    t.call("is_breakout", [[15, 12, 11, 13], 2], True, "Only use the last `lookback` closes before the latest.")
    t.call("is_breakout", [[10, 13, 13], 2], False, "The latest close must be strictly above the window high.")
    t.call("is_breakout", [[10, 12], 5], False, "Return False when there are not enough closes.")

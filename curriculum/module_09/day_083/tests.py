def check(t):
    t.call("parse_price", ["101.5"], 101.5)
    t.raises("parse_price", ["n/a"], ValueError, "Let the error from float() pass through.")
    t.raises("parse_price", ["0"], ValueError, "Raise a ValueError for zero.")
    t.raises("parse_price", ["-5"], ValueError, "Raise a ValueError for negative prices.")
    t.call("safe_price", ["n/a", 100.0], 100.0, "Return the fallback when parse_price fails.")
    t.call("safe_price", ["-1", 7.0], 7.0)
    t.call("safe_price", ["50", 7.0], 50.0)

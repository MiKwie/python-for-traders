def check(t):
    t.call("price_bounds", [[3.0, 1.0, 2.0]], (1.0, 3.0), "Return the lowest price first, then the highest.")
    t.var("low", 209.68, "Unpack the result: `low, high = ...`")
    t.var("high", 227.48)

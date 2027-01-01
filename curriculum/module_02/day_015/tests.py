def check(t):
    t.call("total_return", [[100.0, 90.0, 110.0]], 0.10, "Divide the last price by the first and subtract 1.")
    t.call("total_return", [[227.48, 220.84, 216.98, 209.68, 213.49]], 213.49 / 227.48 - 1)
    t.call("total_return", [[100.0]], 0.0)
    t.call("total_return", [[]], 0.0, "Handle an empty list before indexing.")

def check(t):
    t.call("fill_price", ["BUY", 100, 0.02, 10_000, 1_000_000], 100.2, "Buys fill above the price.")
    t.call("fill_price", ["SELL", 100, 0.02, 10_000, 1_000_000], 99.8, "Sells fill below the price.")
    t.call("fill_price", ["BUY", 50, 0.01, 40_000, 1_000_000], 50.05, "Use k and the square root of the volume share.", k=0.5)
    t.true(t.get("fill_price")("BUY", 100, 0.02, 200_000, 1_000_000) is None, "Return None when the order is more than 10% of volume.", "Oversized orders are refused")

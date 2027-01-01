def check(t):
    t.call("position_shares", [100_000, 200, 5], 100, "Risk budget 1,000 divided by 10 per share.")
    t.call("position_shares", [100_000, 200, 0.5], 500, "Limit the size to what the capital can buy.")
    t.call("position_shares", [50_000, 100, 3], 41, "Use the risk and multiple parameters and round down.", risk=0.005, multiple=2)
    t.call("position_shares", [50_000, 100, 0], 0, "An ATR of zero must return 0.")

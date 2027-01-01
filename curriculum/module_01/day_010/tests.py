def check(t):
    t.call("plan_trade", [20_000, 0.01, 50, 48, 55], 100, "Risk budget 200, risk per unit 2.")
    t.call("plan_trade", [20_000, 0.01, 50, 48, 51], "POOR REWARD")
    t.call("plan_trade", [20_000, 0.01, 50, 50, 55], "INVALID STOP", "Check for a zero stop distance first.")
    t.call("plan_trade", [10_000, 0.01, 100, 103, 94], 33, "Shorts should work, and the size rounds down.")

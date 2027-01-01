def check(t):
    t.var("equity", 100_000 * 0.98 ** 10, "Multiply equity by `1 - risk` once per loss.")
    t.var("drawdown", 1 - 0.98 ** 10, "Use 1 minus the final equity divided by the start.")
    t.rerun({"risk": 0.05, "losses": 4}, {"equity": 100_000 * 0.95 ** 4, "drawdown": 1 - 0.95 ** 4})

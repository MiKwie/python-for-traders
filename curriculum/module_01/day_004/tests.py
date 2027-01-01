def check(t):
    t.var("risk_amount", 400.0, "Multiply the account by the risk fraction.")
    t.var("risk_per_share", 8, "Use the absolute distance between entry and stop.")
    t.var("shares", 50, "Divide the risk amount by the risk per share.")
    t.rerun({"entry": 100, "stop": 97, "account": 10_000}, {"shares": 16}, "Round down with `//`, and use `abs()` so longs work too.")

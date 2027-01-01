def check(t):
    t.var("pnl", 275.0, "For a short, profit per share is entry minus exit.")
    t.rerun({"entry_price": 100.0, "exit_price": 104.0, "shares": 10}, {"pnl": -40.0})

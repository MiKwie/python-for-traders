def check(t):
    t.call("trade_pnl", ["LONG", 100, 105, 10], 50.0, "For a long, use exit minus entry.")
    t.call("trade_pnl", ["SHORT", 100, 105, 10], -50.0, "For a short, use entry minus exit.")
    t.call("trade_pnl", ["LONG", 20, 21, 100], 95.0, "Subtract the fee.", fee=5)
    t.call("trade_pnl", ["SHORT", 50, 45, 10], 47.0, "Fees reduce P&L for shorts too.", fee=3)

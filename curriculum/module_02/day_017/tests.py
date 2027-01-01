def check(t):
    t.var("win_rate", 0.6, "Divide the number of winners by the number of trades.")
    t.var("profit_factor", 3.75, "Divide gross profit by gross loss, both as positive numbers.")
    other = [{"symbol": "A", "pnl": 100.0}, {"symbol": "B", "pnl": -50.0}]
    t.rerun({"journal": other}, {"win_rate": 0.5, "profit_factor": 2.0})

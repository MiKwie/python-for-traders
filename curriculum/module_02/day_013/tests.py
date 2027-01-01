def check(t):
    t.call("apply_fill", [{"AAPL": 100}, "AAPL", -40], {"AAPL": 60}, "Add the quantity to the existing position.")
    t.call("apply_fill", [{"AAPL": 100}, "MSFT", 10], {"AAPL": 100, "MSFT": 10}, "A missing symbol starts at 0. Try `.get(symbol, 0)`.")
    t.call("apply_fill", [{}, "BTCUSD", -2], {"BTCUSD": -2})

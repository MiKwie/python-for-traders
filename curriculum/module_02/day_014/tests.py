def check(t):
    t.var("overlap", {"AAPL", "BTCUSD"}, "Use `&` between two sets.")
    t.var("momentum_only", {"NVDA"}, "Use `-`, with momentum first.")
    t.rerun({"momentum": ["GOLD", "AAPL"], "mean_reversion": ["AAPL"]}, {"overlap": {"AAPL"}, "momentum_only": {"GOLD"}})

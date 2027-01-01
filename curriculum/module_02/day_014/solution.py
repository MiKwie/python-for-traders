momentum = ["NVDA", "BTCUSD", "AAPL", "NVDA"]
mean_reversion = ["AAPL", "EURUSD", "BTCUSD"]

overlap = set(momentum) & set(mean_reversion)
momentum_only = set(momentum) - set(mean_reversion)

print(sorted(overlap), sorted(momentum_only))

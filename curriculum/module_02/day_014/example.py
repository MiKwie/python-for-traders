trades = ["AAPL", "NVDA", "AAPL", "GOLD", "NVDA"]
watchlist = {"AAPL", "MSFT", "GOLD", "BTCUSD"}

traded = set(trades)

print(f"Unique symbols: {sorted(traded)}")
print(f"Traded and watched: {sorted(traded & watchlist)}")
print(f"Watched, not traded: {sorted(watchlist - traded)}")
print(f"Traded off-list: {sorted(traded - watchlist)}")

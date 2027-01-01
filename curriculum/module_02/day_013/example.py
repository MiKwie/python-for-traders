holdings = {"AAPL": 100, "MSFT": 40}

holdings["NVDA"] = 25      # new position
holdings["AAPL"] += 50     # add to a position

print(holdings)
print(holdings["AAPL"])
print(holdings.get("TSLA", 0))

trade = {"symbol": "AAPL", "side": "LONG", "entry": 238.03, "size": 50}
print(f"{trade['side']} {trade['size']} {trade['symbol']}")

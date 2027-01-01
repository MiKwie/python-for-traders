journal = [
    {"symbol": "AAPL", "pnl": 420.0},
    {"symbol": "EURUSD", "pnl": -150.0},
    {"symbol": "AAPL", "pnl": -80.0},
    {"symbol": "GOLD", "pnl": 310.0},
]

by_symbol = {}
for number, trade in enumerate(journal, start=1):
    symbol = trade["symbol"]
    by_symbol[symbol] = by_symbol.get(symbol, 0) + trade["pnl"]
    print(f"Trade {number}: {symbol} {trade['pnl']:+.2f}")

for symbol, pnl in by_symbol.items():
    print(f"{symbol} total: {pnl:+.2f}")

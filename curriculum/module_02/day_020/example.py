journal = [
    {"symbol": "AAPL", "side": "LONG", "entry": 238.03, "exit": 239.07, "size": 100},
    {"symbol": "AAPL", "side": "SHORT", "entry": 227.48, "exit": 216.98, "size": 50},
    {"symbol": "EURUSD", "side": "LONG", "entry": 1.0850, "exit": 1.0830, "size": 50_000},
]

symbols = set()
pnls = []
for trade in journal:
    move = trade["exit"] - trade["entry"]
    if trade["side"] == "SHORT":
        move = -move
    pnls.append(round(move * trade["size"], 2))
    symbols.add(trade["symbol"])

print(f"Symbols: {sorted(symbols)}")
print(f"P&L per trade: {pnls}")
print(f"Expectancy: {sum(pnls) / len(pnls):.2f}")

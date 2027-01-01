journal = [
    {"symbol": "AAPL", "pnl": 420.0},
    {"symbol": "EURUSD", "pnl": -150.0},
    {"symbol": "NVDA", "pnl": -90.0},
    {"symbol": "GOLD", "pnl": 300.0},
    {"symbol": "BTCUSD", "pnl": 180.0},
]

wins = 0
gross_profit = 0
gross_loss = 0

for trade in journal:
    if trade["pnl"] > 0:
        wins += 1
        gross_profit += trade["pnl"]
    else:
        gross_loss -= trade["pnl"]

win_rate = wins / len(journal)
profit_factor = gross_profit / gross_loss
print(win_rate, profit_factor)

def trade_pnl(side, entry, exit_price, size, fee=0.0):
    if side == "LONG":
        gross = (exit_price - entry) * size
    else:
        gross = (entry - exit_price) * size
    return gross - fee


print(trade_pnl("LONG", 100, 105, 10))
print(trade_pnl("SHORT", 100, 105, 10, fee=2))

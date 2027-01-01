def apply_fill(holdings, symbol, quantity):
    holdings[symbol] = holdings.get(symbol, 0) + quantity
    return holdings


book = {"AAPL": 100}
print(apply_fill(book, "AAPL", -40))
print(apply_fill(book, "GOLD", 5))

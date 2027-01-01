raw_symbol = " eur/usd "
side = "BUY"
price = 1.0850
notional = 100000

symbol = raw_symbol.strip().upper()

print(symbol)
print(f"{side} {symbol} at {price:.4f}")
print(f"Notional: {notional:,.2f} EUR")

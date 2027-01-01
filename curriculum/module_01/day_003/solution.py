raw_symbol = " btc/usd "
side = "SELL"
price = 64250.5

symbol = raw_symbol.strip().upper().replace("/", "")
message = f"{side} {symbol} at {price:,.2f}"

print(message)

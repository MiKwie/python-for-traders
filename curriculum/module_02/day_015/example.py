# AAPL closes, 3-7 March 2025
closes = [238.03, 235.93, 235.74, 235.33, 239.07]

latest = closes[-1]
previous = closes[-2]
change = latest / previous - 1

print(f"First close: {closes[0]}")
print(f"Latest close: {latest}")
print(f"Day change: {change:.2%}")

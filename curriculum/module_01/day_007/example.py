price = 98.0
stop = 99.0
target = 108.0

if price <= stop:
    action = "EXIT: stop hit"
elif price >= target:
    action = "EXIT: target hit"
else:
    action = "HOLD"

print(action)

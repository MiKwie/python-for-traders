fill = ("AAPL", 238.03, 100)

symbol, price, size = fill
print(f"{symbol}: {size} @ {price} = {price * size:,.2f}")


def bracket(entry, risk):
    stop = entry - risk
    target = entry + 2 * risk
    return stop, target


stop, target = bracket(238.03, 5)
print(f"Stop {stop:.2f}, target {target:.2f}")

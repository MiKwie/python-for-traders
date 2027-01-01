import math


def fill_price(side, price, daily_vol, order, volume, k=1.0):
    if order > 0.10 * volume:
        return None
    impact = k * daily_vol * math.sqrt(order / volume)
    if side == "BUY":
        return price * (1 + impact)
    return price * (1 - impact)


print(fill_price("BUY", 100, 0.02, 10_000, 1_000_000))
print(fill_price("SELL", 100, 0.02, 10_000, 1_000_000))

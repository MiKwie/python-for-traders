def position_shares(capital, price, atr, risk=0.01, multiple=2):
    if atr <= 0:
        return 0
    by_risk = capital * risk // (atr * multiple)
    by_cash = capital // price
    return int(min(by_risk, by_cash))


print(position_shares(100_000, 200, 5))
print(position_shares(100_000, 200, 0.5))

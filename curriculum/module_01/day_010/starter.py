def plan_trade(account, risk_fraction, entry, stop, target):
    # 1. Reject a missing stop distance
    # 2. Reject reward/risk below 2
    # 3. Return the size, rounded down
    return ...


print(plan_trade(20_000, 0.01, 50, 48, 55))
print(plan_trade(20_000, 0.01, 50, 48, 51))

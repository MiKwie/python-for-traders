def plan_trade(account, risk_fraction, entry, stop, target):
    risk = abs(entry - stop)
    if risk == 0:
        return "INVALID STOP"
    if abs(target - entry) / risk < 2:
        return "POOR REWARD"
    return account * risk_fraction // risk


print(plan_trade(20_000, 0.01, 50, 48, 55))
print(plan_trade(20_000, 0.01, 50, 48, 51))

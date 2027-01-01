def position_size(account, risk_fraction, entry, stop):
    risk_amount = account * risk_fraction
    risk_per_unit = abs(entry - stop)
    return risk_amount // risk_per_unit


print(position_size(50_000, 0.01, 185, 180))
print(position_size(50_000, 0.01, 420, 428))

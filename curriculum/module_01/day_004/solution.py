account = 80_000
risk_fraction = 0.005
entry = 420
stop = 428

risk_amount = account * risk_fraction
risk_per_share = abs(entry - stop)
shares = risk_amount // risk_per_share

print(shares)

account = 50_000
risk_fraction = 0.01      # 1% per trade
entry = 185.00
stop = 183.125

risk_amount = account * risk_fraction
risk_per_share = abs(entry - stop)
shares = risk_amount // risk_per_share

print(f"Risk budget: {risk_amount:.2f} USD")
print(f"Risk per share: {risk_per_share:.3f} USD")
print(f"Shares: {shares:.0f}")

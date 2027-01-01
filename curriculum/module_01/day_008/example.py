balance = 10_000

for month in range(1, 7):
    balance *= 1.02
    print(f"Month {month}: {balance:,.2f}")

print(f"Total growth: {balance / 10_000 - 1:.2%}")

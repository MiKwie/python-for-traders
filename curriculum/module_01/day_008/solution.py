start = 100_000
risk = 0.02
losses = 10

equity = start
for trade in range(losses):
    equity *= 1 - risk

drawdown = 1 - equity / start
print(f"{equity:,.2f}")
print(drawdown)

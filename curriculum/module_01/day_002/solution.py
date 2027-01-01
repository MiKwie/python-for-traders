units = 25_000
pip_size = 0.0001
pips_gained = 42

pip_value = units * pip_size
pnl = round(pip_value * pips_gained, 2)

print(pip_value)
print(pnl)

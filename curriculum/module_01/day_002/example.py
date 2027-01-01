units = 100_000        # one standard lot: an int
entry = 1.0850         # a float
exit_price = 1.0892
pip_size = 0.0001

pips = (exit_price - entry) / pip_size

print(type(units))
print(type(entry))
print(pips)
print(round(pips, 1))

vix = 22

if vix >= 30:
    regime = "HIGH"
    size_multiplier = 0.5
elif vix >= 15:
    regime = "NORMAL"
    size_multiplier = 1.0
else:
    regime = "LOW"
    size_multiplier = 1.25

print(regime, size_multiplier)

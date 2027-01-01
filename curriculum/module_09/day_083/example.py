raw_prices = ["1.0850", "1.0862", "n/a", "1.0871", ""]

good = []
bad = []
for text in raw_prices:
    try:
        good.append(float(text))
    except ValueError as error:
        bad.append(text)
        print(f"Skipped: {error}")

print(f"Valid: {good}")
print(f"Share of bad values: {len(bad) / len(raw_prices):.0%}")


def set_risk(fraction):
    if not 0 < fraction <= 0.05:
        raise ValueError(f"risk {fraction} is outside 0 to 0.05")
    return fraction


try:
    set_risk(0.5)
except ValueError as error:
    print(f"Rejected: {error}")

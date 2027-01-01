def parse_price(text):
    return ...


def safe_price(text, fallback):
    return ...


print(parse_price("101.5"))
print(safe_price("n/a", 100.0))

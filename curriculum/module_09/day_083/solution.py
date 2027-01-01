def parse_price(text):
    price = float(text)
    if price <= 0:
        raise ValueError(f"price must be positive, got {price}")
    return price


def safe_price(text, fallback):
    try:
        return parse_price(text)
    except ValueError:
        return fallback


print(parse_price("101.5"))
print(safe_price("n/a", 100.0))

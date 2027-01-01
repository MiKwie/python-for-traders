from datetime import datetime, timezone


def to_utc(value):
    if value > 100_000_000_000:
        value = value / 1000
    return datetime.fromtimestamp(value, timezone.utc)


print(to_utc(1759276800))
print(to_utc(1759276800000))

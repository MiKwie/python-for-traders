from datetime import date, timedelta


def next_weekday(d):
    result = d + timedelta(days=1)
    if result.weekday() == 5:
        result += timedelta(days=2)
    elif result.weekday() == 6:
        result += timedelta(days=1)
    return result


print(next_weekday(date(2025, 3, 14)))

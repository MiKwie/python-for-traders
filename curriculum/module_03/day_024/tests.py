def check(t):
    from datetime import date
    t.call("next_weekday", [date(2025, 3, 14)], date(2025, 3, 17), "Friday should lead to Monday.")
    t.call("next_weekday", [date(2025, 3, 12)], date(2025, 3, 13))
    t.call("next_weekday", [date(2025, 3, 15)], date(2025, 3, 17), "Saturday should lead to Monday.")
    t.call("next_weekday", [date(2025, 12, 31)], date(2026, 1, 1), "Year ends should work too.")

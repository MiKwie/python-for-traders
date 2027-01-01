def check(t):
    from datetime import datetime
    from zoneinfo import ZoneInfo
    utc = ZoneInfo("UTC")
    t.call("is_us_session", [datetime(2025, 3, 14, 13, 30, tzinfo=utc)], True, "In mid-March, 13:30 UTC is 09:30 in New York.")
    t.call("is_us_session", [datetime(2025, 2, 14, 13, 30, tzinfo=utc)], False, "In February, 13:30 UTC is 08:30 in New York.")
    t.call("is_us_session", [datetime(2025, 3, 14, 20, 0, tzinfo=utc)], False, "16:00 is not included.")
    t.call("is_us_session", [datetime(2025, 3, 15, 15, 0, tzinfo=utc)], False, "Saturday is not a session.")

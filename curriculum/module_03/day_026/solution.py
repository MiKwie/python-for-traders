from datetime import datetime, time
from zoneinfo import ZoneInfo


def is_us_session(moment):
    local = moment.astimezone(ZoneInfo("America/New_York"))
    in_hours = time(9, 30) <= local.time() < time(16, 0)
    return local.weekday() < 5 and in_hours


print(is_us_session(datetime(2025, 3, 14, 14, 0, tzinfo=ZoneInfo("UTC"))))

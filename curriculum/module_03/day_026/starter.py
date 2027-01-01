from datetime import datetime, time
from zoneinfo import ZoneInfo


def is_us_session(moment):
    return ...


print(is_us_session(datetime(2025, 3, 14, 14, 0, tzinfo=ZoneInfo("UTC"))))

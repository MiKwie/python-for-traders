from datetime import datetime
from zoneinfo import ZoneInfo

new_york = ZoneInfo("America/New_York")
london = ZoneInfo("Europe/London")
utc = ZoneInfo("UTC")

for month, day in [(2, 14), (3, 14), (4, 14)]:
    opening = datetime(2025, month, day, 9, 30, tzinfo=new_york)
    in_london = opening.astimezone(london).strftime("%H:%M")
    in_utc = opening.astimezone(utc).strftime("%H:%M")
    print(f"{opening:%d %b}: London {in_london}, UTC {in_utc}")

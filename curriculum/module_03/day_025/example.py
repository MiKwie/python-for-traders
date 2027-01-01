import csv
from datetime import datetime, timezone

with open("data/btcusd_1h.csv", newline="") as file:
    bars = list(csv.DictReader(file))

raw = int(bars[0]["open_time_ms"])
opened = datetime.fromtimestamp(raw / 1000, timezone.utc)

print(f"Raw value: {raw}")
print(f"UTC time: {opened}")
print(f"Hour of day: {opened.hour}")

second = datetime.fromtimestamp(int(bars[1]["open_time_ms"]) / 1000, timezone.utc)
print(f"Bar length: {second - opened}")

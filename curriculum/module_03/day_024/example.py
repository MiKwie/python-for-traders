from datetime import date, datetime, timedelta

entry = date.fromisoformat("2025-03-10")
exit_date = date.fromisoformat("2025-03-14")

print(f"Held for {(exit_date - entry).days} calendar days")
print(entry.strftime("%A %d %B %Y"))
print(f"Review date: {entry + timedelta(days=30)}")

us_style = datetime.strptime("03/04/2025", "%m/%d/%Y").date()
uk_style = datetime.strptime("03/04/2025", "%d/%m/%Y").date()
print(us_style, uk_style)

import csv

bars = []
with open("data/aapl.csv", newline="") as file:
    for row in csv.DictReader(file):
        bars.append(row)

first = bars[0]
print(first)
print(type(first["close"]))

widest = 0
widest_date = ""
for bar in bars:
    day_range = float(bar["high"]) - float(bar["low"])
    if day_range > widest:
        widest = day_range
        widest_date = bar["date"]

print(f"Widest range: {widest:.2f} on {widest_date}")

import json

with open("data/metadata/aapl.json") as file:
    info = json.load(file)

print(info["instrument"])
print(f"Provider: {info['provider']}")
print(f"Time zone: {info['timezone']}")
print(f"Adjustment: {info['price_adjustment']}")

start, end = info["date_range"]
print(f"From {start} to {end}")

settings = {"symbol": "AAPL", "risk": 0.01, "live": False}
print(json.dumps(settings))

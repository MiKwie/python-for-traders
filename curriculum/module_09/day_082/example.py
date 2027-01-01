from urllib.parse import urlencode

base = "https://api.example.com/candles"
params = {"symbol": "BTCUSDT", "interval": "1h", "limit": 5}
print(f"{base}?{urlencode(params)}")

# A stand-in server: busy twice, then successful
answers = [429, 503, 200]


def fake_get(attempt):
    return answers[attempt]


for attempt in range(3):
    status = fake_get(attempt)
    if status == 200:
        print(f"Attempt {attempt + 1}: success")
        break
    wait = 2 ** attempt
    print(f"Attempt {attempt + 1}: status {status}, wait {wait}s")

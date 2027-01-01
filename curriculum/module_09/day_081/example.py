import json
import pandas as pd

response_text = """[
  [1759276800000, "114048.94", "114308.00", "113966.67", "114239.53", "434.59016"],
  [1759280400000, "114239.53", "114550.00", "114142.99", "114549.99", "597.2536"]
]"""

rows = json.loads(response_text)
print(f"{len(rows)} candles, close arrives as {type(rows[0][4])}")

df = pd.DataFrame(rows, columns=["open_time", "open", "high", "low", "close", "volume"])
df["open_time"] = pd.to_datetime(df["open_time"], unit="ms", utc=True)
df = df.set_index("open_time").astype(float)

print(df)
print(f"Average close: {df['close'].mean():.2f}")

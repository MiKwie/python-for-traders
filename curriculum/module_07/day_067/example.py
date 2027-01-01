import pandas as pd


def simulate_long(bars, stop, target):
    for row in bars.itertuples():
        if row.open <= stop:
            return row.Index, row.open, "gap through stop"
        if row.low <= stop:
            return row.Index, stop, "stop"
        if row.high >= target:
            return row.Index, target, "target"
    return bars.index[-1], bars["close"].iloc[-1], "still open"


df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")

for entry_day in ["2025-04-01", "2025-06-24", "2025-09-10"]:
    entry = df.loc[entry_day, "close"]
    after = df.loc[entry_day:].iloc[1:]
    day, price, reason = simulate_long(after, entry * 0.95, entry * 1.10)
    print(f"{entry_day}: exit {day:%Y-%m-%d} at {price:.2f}, {reason}, {price / entry - 1:+.1%}")

import pandas as pd

for name in ["aapl", "gold"]:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    previous = df["close"].shift(1)

    true_range = pd.concat([
        df["high"] - df["low"],
        (df["high"] - previous).abs(),
        (df["low"] - previous).abs(),
    ], axis=1).max(axis=1)
    atr = true_range.ewm(alpha=1 / 14, adjust=False, min_periods=14).mean()

    last = df["close"].iloc[-1]
    print(f"{name}: close {last:.2f}, ATR {atr.iloc[-1]:.2f} ({atr.iloc[-1] / last:.1%})")
    print(f"  2-ATR stop for a long: {last - 2 * atr.iloc[-1]:.2f}")

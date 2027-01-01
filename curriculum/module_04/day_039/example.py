import pandas as pd

for name in ["aapl", "gold", "treasury"]:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    gaps = df.index.to_series().diff() > pd.Timedelta(days=5)
    print(f"{name}: {len(df)} rows, {df.isna().sum().sum()} missing, {gaps.sum()} long gaps")

    if "high" in df.columns:
        impossible = (df["high"] < df["low"]) | (df["close"] > df["high"]) | (df["close"] < df["low"])
        moves = df["close"].pct_change()
        print(f"  Impossible bars: {impossible.sum()}")
        print(f"  Largest move: {moves[moves.abs().idxmax()]:+.1%} on {moves.abs().idxmax():%Y-%m-%d}")

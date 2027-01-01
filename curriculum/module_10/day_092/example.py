from research_kit import load_prices

for name in ["aapl", "gold"]:
    df = load_prices(f"data/{name}.csv")
    moves = df["close"].pct_change().abs()
    gaps = df.index.to_series().diff().dt.days

    print(f"{name}: {len(df)} rows")
    print(f"  Largest move: {moves.max():.1%}")
    print(f"  Longest gap: {gaps.max():.0f} days")

from research_kit import load_prices

df = load_prices("data/aapl.csv")

for window in [20, 50, 200]:
    average = df["close"].rolling(window).mean()
    first = average.first_valid_index()
    lost = average.isna().sum()
    print(f"SMA {window}: first value {first:%Y-%m-%d}, {lost} rows of warm-up ({lost / len(df):.0%})")

import pandas as pd

for name in ["aapl", "btcusd", "eurusd"]:
    df = pd.read_csv(f"data/{name}.csv", parse_dates=["date"], index_col="date")
    print(
        f"{name}: {len(df)} rows, "
        f"{df.isna().sum().sum()} gaps, "
        f"{df.index.duplicated().sum()} duplicates, "
        f"sorted {df.index.is_monotonic_increasing}"
    )

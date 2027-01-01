def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    df["body"] = df["close"] - df["open"]
    year = df.loc["2024"]
    t.true("body" in t.get("df").columns, "Add a `body` column to `df`.", "`body` column added")
    t.var("strong", year[year["body"] > 4], "Keep only 2024 rows with a body above 4, and keep all columns.")

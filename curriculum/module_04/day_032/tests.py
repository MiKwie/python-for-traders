def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    change = df["close"].diff()
    t.true("change" in t.get("df").columns, "Add a `change` column to `df`.", "`change` column added")
    t.var("by_weekday", change.groupby(df.index.dayofweek).mean(), "Group the change column by `df.index.dayofweek` and take the mean.")

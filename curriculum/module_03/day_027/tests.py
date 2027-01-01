def check(t):
    import pandas as pd
    df = pd.read_csv("data/aapl.csv", parse_dates=["date"], index_col="date")
    t.true(isinstance(t.get("df"), pd.DataFrame), "`df` should be a DataFrame made by `pd.read_csv`.")
    t.true(isinstance(t.get("df").index, pd.DatetimeIndex), "Use `parse_dates` and `index_col` so that the index holds dates.", "The index holds dates")
    t.var("top", df["high"].max(), "Use the high column, not the close.")
    t.var("bottom", df["low"].min(), "Use the low column.")
    t.var("days", len(df))
